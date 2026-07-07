from pathlib import Path

from celery import shared_task

from django.core.files import File

from projects.models import Project

from analyzer.models import Analysis
from analyzer.services import (
    extract_zip,
    clone_repository,
    analyze_project,
    run_ai_analysis,
    calculate_scores,
)
from analyzer.pdf_service import create_pdf_report


@shared_task
def analyze_project_task(project_id):

    project = Project.objects.get(id=project_id)

    project.status = "analyzing"
    project.save()

    project_folder = None

    # --------------------------------------------------
    # GitHub Repository
    # --------------------------------------------------
    if project.github_url:

        project_folder = (
            Path("media")
            / "repositories"
            / f"project_{project.id}"
        )

        project_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        clone_repository(
            project.github_url,
            str(project_folder)
        )

    # --------------------------------------------------
    # ZIP
    # --------------------------------------------------
    elif project.zip_file:

        project_folder = (
            Path("media")
            / "extracted"
            / f"project_{project.id}"
        )

        project_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        extract_zip(
            project.zip_file.path,
            str(project_folder)
        )

    else:

        project.status = "failed"
        project.save()
        return
            # --------------------------------------------------
    # Static Analysis
    # --------------------------------------------------
    report = analyze_project(str(project_folder))

    # --------------------------------------------------
    # AI Analysis
    # --------------------------------------------------
    ai_report = run_ai_analysis(
        report["pylint"],
        report["bandit"],
        report["radon"],
        project.language,
    )

    # --------------------------------------------------
    # Score Calculation
    # --------------------------------------------------
    scores = calculate_scores(
        report["pylint"],
        report["bandit"],
        report["radon"],
    )

    # --------------------------------------------------
    # Database
    # --------------------------------------------------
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

    # --------------------------------------------------
    # PDF Report
    # --------------------------------------------------
    pdf_path = create_pdf_report(analysis)

    with open(pdf_path, "rb") as pdf_file:

        analysis.pdf_report.save(
            Path(pdf_path).name,
            File(pdf_file),
            save=False,
        )

    analysis.save()

    # --------------------------------------------------
    # Project Status
    # --------------------------------------------------
    project.status = "completed"
    project.save()