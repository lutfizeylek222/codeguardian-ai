from rest_framework import serializers

from .models import Project


class ProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "github_url",
            "zip_file",
            "language",
            "status",
            "created_at",
            "updated_at",
            "user",
        ]

        read_only_fields = [
            "id",
            "status",
            "created_at",
            "updated_at",
            "user",
        ]

    def validate(self, attrs):
        """
        Kullanıcı ya ZIP yüklemeli ya da GitHub URL girmelidir.
        """

        github_url = attrs.get("github_url")
        zip_file = attrs.get("zip_file")

        if not github_url and not zip_file:
            raise serializers.ValidationError(
                "GitHub URL veya ZIP dosyası zorunludur."
            )

        if github_url and zip_file:
            raise serializers.ValidationError(
                "Aynı anda hem GitHub URL hem ZIP yükleyemezsiniz."
            )

        return attrs