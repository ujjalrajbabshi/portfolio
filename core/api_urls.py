from django.urls import path
from . import api

urlpatterns = [
    path("", api.api_root, name="api-root"),
    path("projects/", api.ProjectList.as_view(), name="api-project-list"),
    path("projects/<slug:slug>/", api.ProjectDetail.as_view(), name="api-project-detail"),
    path("services/", api.ServiceList.as_view(), name="api-service-list"),
    path("skills/", api.SkillList.as_view(), name="api-skill-list"),
    path("contact/", api.contact_create, name="api-contact"),
]
