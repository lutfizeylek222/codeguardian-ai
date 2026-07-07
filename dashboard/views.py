from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from projects.models import Project
from analyzer.models import Analysis


class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        projects = Project.objects.filter(user=request.user)

        analyses = Analysis.objects.filter(
            project__user=request.user
        )

        data = {
            "total_projects": projects.count(),

            "total_analyses": analyses.count(),

            "completed_projects": projects.filter(
                status="completed"
            ).count(),

            "pending_projects": projects.filter(
                status="pending"
            ).count(),

            "failed_projects": projects.filter(
                status="failed"
            ).count(),

            "pdf_reports": analyses.exclude(
                pdf_report=""
            ).count(),

            "ai_reports": analyses.exclude(
                ai_report=""
            ).count(),

            "latest_projects": [
                {
                    "id": project.id,
                    "name": project.name,
                    "status": project.status,
                    "created_at": project.created_at,
                }
                for project in projects.order_by("-created_at")[:5]
            ]
        }

        return Response(data)