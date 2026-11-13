from django.conf import settings
from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .forms import ContactForm
from .models import Project, Service, Skill

def home(request):
    projects = Project.objects.filter(is_published=True)
    services = Service.objects.filter(is_active=True)
    skills = Skill.objects.all()
    form = ContactForm()
    context = {
        "projects": projects,
        "featured_projects": projects.filter(featured=True)[:3],
        "services": services,
        "skills": skills,
        "skill_categories": skills.values_list("category", flat=True).distinct(),
        "form": form,
        "site_url": settings.SITE_URL,
        "contact_email": settings.CONTACT_EMAIL,
    }
    return render(request, "core/home.html", context)

@require_POST
def contact(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Thanks for reaching out. Your message has been received.")
    else:
        messages.error(request, "Please check the form and try again.")
    return redirect("/#contact")

def robots_txt(request):
    body = f"User-agent: *\\nAllow: /\\nSitemap: {settings.SITE_URL}/sitemap.xml\\n"
    return HttpResponse(body, content_type="text/plain")
