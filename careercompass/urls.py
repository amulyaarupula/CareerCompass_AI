
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from core import views


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.dashboard, name="dashboard"),
    path("profile/", views.profile, name="profile"),
    path("resume/", views.resume, name="resume"),
    path("careers/", views.careers, name="careers"),

    path("roadmap/", views.roadmap, name="roadmap"),

    # Individual roadmap topic page
    path(
        "roadmap/<slug:career_slug>/<int:step_index>/",
        views.topic_detail,
        name="topic_detail"
    ),

    path("jobs/", views.jobs, name="jobs"),
] + static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)
