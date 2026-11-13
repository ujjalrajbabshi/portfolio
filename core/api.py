from rest_framework import generics, status
from rest_framework.decorators import api_view, throttle_classes
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from .models import Project, Service, Skill
from .serializers import ContactInquirySerializer, ProjectSerializer, ServiceSerializer, SkillSerializer

class ContactRateThrottle(AnonRateThrottle):
    rate = "5/hour"

class ProjectList(generics.ListAPIView):
    serializer_class = ProjectSerializer
    queryset = Project.objects.filter(is_published=True)

class ProjectDetail(generics.RetrieveAPIView):
    serializer_class = ProjectSerializer
    queryset = Project.objects.filter(is_published=True)
    lookup_field = "slug"

class ServiceList(generics.ListAPIView):
    serializer_class = ServiceSerializer
    queryset = Service.objects.filter(is_active=True)

class SkillList(generics.ListAPIView):
    serializer_class = SkillSerializer
    queryset = Skill.objects.all()

@api_view(["POST"])
@throttle_classes([ContactRateThrottle])
def contact_create(request):
    serializer = ContactInquirySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"detail": "Message received. Thank you."}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def api_root(request):
    return Response({
        "name": "Ujjal Rajbanshi Portfolio API",
        "version": "1.0",
        "endpoints": {
            "projects": request.build_absolute_uri("projects/"),
            "services": request.build_absolute_uri("services/"),
            "skills": request.build_absolute_uri("skills/"),
            "contact": request.build_absolute_uri("contact/"),
        },
    })
