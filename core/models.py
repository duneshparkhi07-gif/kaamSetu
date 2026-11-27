from django.conf import settings
from django.db import models


class WorkerProfile(models.Model):

    SKILL_CHOICES = [
        ("construction_helper", "Construction Helper"),
        ("mason", "Mason"),
        ("painter", "Painter"),
        ("electrician", "Electrician"),
        ("plumber", "Plumber"),
        ("loader", "Loader"),
        ("factory_worker", "Factory Worker"),
        ("farm_worker", "Farm Worker"),
        ("driver", "Driver"),
        ("other", "Other"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="worker_profile"
    )

    phone = models.CharField(max_length=10, unique=True)
    area = models.CharField(max_length=120)
    skill = models.CharField(max_length=40, choices=SKILL_CHOICES)
    expected_daily_wage = models.PositiveIntegerField()
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.first_name} - {self.skill}"


class EmployerProfile(models.Model):

    EMPLOYER_TYPES = [
        ("contractor", "Contractor"),
        ("factory", "Factory"),
        ("construction_company", "Construction Company"),
        ("shop", "Shop / Business"),
        ("farmer", "Farmer"),
        ("other", "Other"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="employer_profile"
    )

    contact_name = models.CharField(max_length=100)
    business_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=10, unique=True)

    employer_type = models.CharField(
        max_length=30,
        choices=EMPLOYER_TYPES
    )

    area = models.CharField(max_length=120)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.business_name


class Job(models.Model):

    STATUS_CHOICES = [
        ("OPEN", "Open"),
        ("FILLED", "Filled"),
        ("CLOSED", "Closed"),
    ]

    employer = models.ForeignKey(
        EmployerProfile,
        on_delete=models.CASCADE,
        related_name="jobs"
    )

    title = models.CharField(max_length=150)

    category = models.CharField(
        max_length=40,
        choices=WorkerProfile.SKILL_CHOICES
    )

    description = models.TextField()
    area = models.CharField(max_length=120)

    daily_wage = models.PositiveIntegerField()
    workers_required = models.PositiveSmallIntegerField(default=1)
    work_date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="OPEN"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} - {self.area}"


class JobApplication(models.Model):

    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("ACCEPTED", "Accepted"),
        ("REJECTED", "Rejected"),
    ]

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    worker = models.ForeignKey(
        WorkerProfile,
        on_delete=models.CASCADE,
        related_name="applications"
    )

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="PENDING"
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-applied_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["job", "worker"],
                name="unique_worker_job_application"
            )
        ]

    def __str__(self):
        return f"{self.worker} - {self.job.title}"
