from rest_framework import serializers
from .models import ContactInquiry, Project, Service, Skill

class ProjectSerializer(serializers.ModelSerializer):
    technology_list = serializers.ReadOnlyField()

    class Meta:
        model = Project
        fields = ["id", "title", "slug", "summary", "description", "technologies",
                  "technology_list", "project_url", "github_url", "category", "featured", "created_at"]

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ["id", "title", "slug", "description", "icon"]

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name", "category", "proficiency"]

class ContactInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInquiry
        fields = ["name", "email", "subject", "message"]
        extra_kwargs = {
            "name": {"max_length": 100},
            "subject": {"max_length": 160},
            "message": {"max_length": 5000},
        }
