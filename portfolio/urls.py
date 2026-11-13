from django.contrib import admin
from django.urls import include, path
from django.contrib.sitemaps.views import sitemap
from core.sitemaps import StaticViewSitemap
from core import views

sitemaps = {"static": StaticViewSitemap}
urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("core.api_urls")),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("robots.txt", views.robots_txt, name="robots"),
    path("", include("core.urls")),
]
