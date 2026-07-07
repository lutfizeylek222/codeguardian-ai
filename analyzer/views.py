from django.http import FileResponse, Http404

from rest_framework import generics, permissions
from rest_framework.views import APIView

from .models import Analysis
from .serializers import AnalysisSerializer


class AnalysisListView(generics.ListAPIView):

    serializer_class = AnalysisSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Analysis.objects.filter(
            project__user=self.request.user
        ).order_by("-created_at")


class AnalysisPDFView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, pk):

        try:
            analysis = Analysis.objects.get(
                pk=pk,
                project__user=request.user
            )
        except Analysis.DoesNotExist:
            raise Http404("Analysis not found.")

        if not analysis.pdf_report:
            raise Http404("PDF report not found.")

        return FileResponse(
            analysis.pdf_report.open("rb"),
            as_attachment=True,
            filename=f"analysis_{analysis.id}.pdf"
        )