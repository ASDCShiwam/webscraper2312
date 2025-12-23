# project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),

    # ✅ Landing dashboard at /
    path("", TemplateView.as_view(template_name="dashboard.html"), name="dashboard"),

    # ✅ PDF Scraper module
    path("pdf/", include("crawler.urls")),

    # ✅ SEO module
    path("seo/", include("seo.urls")),

]

# ✅ In DEBUG: serve MEDIA (uploads). Static is normally served automatically by runserver.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
