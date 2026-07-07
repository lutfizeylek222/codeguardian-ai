from pathlib import Path

from django.core.files import File

from rest_framework import generics, permissions

from .models import Project
from .serializers import ProjectSerializer

from analyzer.models import Analysis
from analyzer.services import (
    extract_zip,
    clone_repository,
    analyze_project,
    run_ai_analysis,
    calculate_scores,
)
from analyzer.pdf_service import create_pdf_report


class ProjectListCreateView(generics.ListCreateAPIView):

    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(user=self.request.user)

    def perform_create(self, serializer):

        project = serializer.save(user=self.request.user)

        project_folder = None

        # ------------------------------------
        # GitHub Repository Analizi
        # ------------------------------------
        if project.github_url:

            project_folder = (
                Path("media")
                / "repositories"
                / f"project_{project.id}"
            )

            project_folder.mkdir(parents=True, exist_ok=True)

            print("Cloning repository...")

            clone_repository(
                project.github_url,
                str(project_folder)
            )

            print("Repository cloned.")

        # ------------------------------------
        # ZIP Analizi
        # ------------------------------------
        elif project.zip_file:

            project_folder = (
                Path("media")
                / "extracted"
                / f"project_{project.id}"
            )

            project_folder.mkdir(parents=True, exist_ok=True)

            print("Extracting ZIP...")

            extract_zip(
                project.zip_file.path,
                str(project_folder)
            )

            print("ZIP extracted.")

        else:
            return

        # ------------------------------------
        # Static Code Analysis
        # ------------------------------------
        print("Running Static Analysis...")

        report = analyze_project(str(project_folder))

        print("\n================= PYLINT REPORT =================")
        print(report["pylint"])
        print("================ END PYLINT REPORT ==============\n")

        print("Static Analysis Finished.")

        # ------------------------------------
        # AI Analysis
        # ------------------------------------
        print("Running AI Analysis...")

        ai_report = run_ai_analysis(
            report["pylint"],
            report["bandit"],
            report["radon"],
            project.language,      # <-- Yeni eklendi
        )

        print("AI Analysis Finished.")

        # ------------------------------------
        # Score Calculation
        # ------------------------------------
        print("Calculating Scores...")

        scores = calculate_scores(
            report["pylint"],
            report["bandit"],
            report["radon"]
        )

        print("Calculated Scores:", scores)

        # ------------------------------------
        # Database
        # ------------------------------------
        print("Saving Analysis...")

        analysis = Analysis.objects.create(
            project=project,
            pylint_report=report["pylint"],
            bandit_report=report["bandit"],
            radon_report=report["radon"],
            ai_report=ai_report,
            code_quality_score=scores["pylint_score"],
            security_score=scores["bandit_score"],
            complexity_score=scores["radon_score"],
            overall_score=scores["overall_score"],
        )

        print("Analysis Saved.")

        # ------------------------------------
        # PDF Report
        # ------------------------------------
        print("Creating PDF...")

        pdf_path = create_pdf_report(analysis)

        with open(pdf_path, "rb") as pdf_file:

            analysis.pdf_report.save(
                Path(pdf_path).name,
                File(pdf_file),
                save=False
            )

        analysis.save()

        print("PDF Saved.")
        print("Project Analysis Completed Successfully.")