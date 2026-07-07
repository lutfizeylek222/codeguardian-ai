from django.urls import path

from .views import (
    AnalysisListView,
    AnalysisPDFView,
)

urlpatterns = [
    path(
        "",
        AnalysisListView.as_view(),
        name="analysis-list"
    ),

    path(
        "<int:pk>/pdf/",
        AnalysisPDFView.as_view(),
        name="analysis-pdf"
    ),
]