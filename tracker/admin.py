from django.contrib import admin
from .models import Company, Application

admin.site.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    search_fields = ("name",)
    list_display = ("name", "website")

admin.site.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("company", "title", "status", "date_applied", "updated_at")
    list_filter = ("status", "company")
    search_fields = ("title", "company__name")
    ordering = ("-date_applied",)
