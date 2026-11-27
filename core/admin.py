from django.contrib import admin

from .models import (
    WorkerProfile,
    EmployerProfile,
    Job,
    JobApplication,
)


@admin.register(WorkerProfile)
class WorkerProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "phone",
        "skill",
        "area",
        "expected_daily_wage",
        "is_available",
    )

    search_fields = ("phone", "area", "user__first_name")
    list_filter = ("skill", "is_available")


@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):

    list_display = (
        "business_name",
        "contact_name",
        "phone",
        "employer_type",
        "area",
    )

    search_fields = ("business_name", "phone", "area")
    list_filter = ("employer_type",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "employer",
        "category",
        "area",
        "daily_wage",
        "workers_required",
        "work_date",
        "status",
    )

    search_fields = ("title", "area", "description")
    list_filter = ("status", "category", "work_date")


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):

    list_display = (
        "job",
        "worker",
        "status",
        "applied_at",
    )

    search_fields = (
        "job__title",
        "worker__phone",
        "worker__user__first_name",
    )

    list_filter = ("status", "applied_at")
