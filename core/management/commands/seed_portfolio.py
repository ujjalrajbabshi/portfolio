from django.core.management.base import BaseCommand
from core.models import Project, Service, Skill

class Command(BaseCommand):
    help = "Create starter portfolio content. Existing records are left untouched."

    def handle(self, *args, **options):
        skills = [
            ("Python", "Backend", 88), ("Django", "Backend", 90),
            ("Django REST Framework", "API Development", 88), ("PostgreSQL", "Database", 82),
            ("HTML5", "Frontend", 90), ("CSS3 & Tailwind CSS", "Frontend", 88),
            ("JavaScript", "Frontend", 72), ("Git & GitHub", "Tools", 80),
        ]
        for i, (name, category, proficiency) in enumerate(skills):
            Skill.objects.get_or_create(name=name, defaults={"category": category, "proficiency": proficiency, "sort_order": i})

        services = [
            ("Custom Website Development", "Responsive business websites and web applications built around your goals.", "globe"),
            ("REST API Development", "Well-structured APIs with validation, pagination, permissions, and clear integration paths.", "braces"),
            ("Backend & Database Systems", "Django backends and PostgreSQL data models designed for maintainability.", "database"),
            ("Website Maintenance", "Bug fixes, performance improvements, deployment support, and ongoing updates.", "wrench"),
        ]
        for i, (title, description, icon) in enumerate(services):
            Service.objects.get_or_create(title=title, defaults={"description": description, "icon": icon, "sort_order": i})

        projects = [
            ("FCBC Nepal Website", "Church website with content management and ministry information.", "Django, PostgreSQL, Tailwind CSS", "https://fcbcnepal.com", "https://github.com/npnexus", "Business Website", True),
            ("Anugraha Pabitra Church", "Church website experience for sermons, ministries, events, and contact inquiries.", "Django, Python, Tailwind CSS", "https://apcnepal.com", "https://github.com/npnexus", "Content Website", True),
            ("REST API Starter", "A sample API project showcasing structured endpoints and JSON responses.", "Django REST Framework, PostgreSQL", "", "https://github.com/npnexus", "REST API", True),
        ]
        for title, summary, technologies, project_url, github_url, category, featured in projects:
            Project.objects.get_or_create(title=title, defaults={
                "summary": summary, "description": summary, "technologies": technologies,
                "project_url": project_url, "github_url": github_url, "category": category,
                "featured": featured, "is_published": True,
            })
        self.stdout.write(self.style.SUCCESS("Starter portfolio content is ready. Review demo entries in Django Admin."))
