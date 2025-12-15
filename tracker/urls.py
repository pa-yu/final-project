from django.urls import path
from . import views

app_name = "tracker"

urlpatterns = [
    path("", views.application_list, name="home"),
    path("applications/", views.application_list, name="application_list"),
    path("applications/new/", views.application_create, name="application_create"),
    path("applications/<int:pk>/edit/", views.application_edit, name="application_edit"),
    path("export/applications.xlsx", views.export_applications_xlsx, name="export_xlsx"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
