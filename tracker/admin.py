from django.contrib import admin
from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "role",
        "status",
        "priority",
        "application_date",
        "deadline",
        "user",
    )

    search_fields = (
        "company_name",
        "role",
        "location",
    )

    list_filter = (
        "status",
        "priority",
        "application_date",
    )

    ordering = ("-created_at",)