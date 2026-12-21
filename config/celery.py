from django.db import models

from projects.models import Project


class Analysis(models.Model):

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="analyses"
    )

    pylint_report = models.TextField(blank=True)

    bandit_report = models.TextField(blank=True)

    radon_report = models.TextField(blank=True)

    ai_report = models.TextField(blank=True)

    pdf_report = models.FileField(
        upload_to="reports/",
        blank=True,
        null=True
    )

    # Scores
    code_quality_score = models.FloatField(default=0)

    security_score = models.FloatField(default=0)

    complexity_score = models.FloatField(default=0)

    overall_score = models.FloatField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Analysis - {self.project.name}"