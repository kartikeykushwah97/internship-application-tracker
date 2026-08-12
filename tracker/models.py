from django.db import models
from django.contrib.auth.models import User

STATUS_CHOICES = [
    ("APPLIED", "Applied"),
    ("ONLINE ASSESSMENT", "Online Assessment"),
    ("INTERVIEW", "Interview"),
    ("OFFER", "Offer"),
    ("REJECTED", "Rejected"),
    ("ACCEPTED", "Accepted"),
    ("DECLINED", "Declined"),
]

PRIORITY_CHOICES = [
    ("LOW", "Low"),
    ("MEDIUM", "Medium"),
    ("HIGH", "High"),
]

class Application(models.Model):
    user = models.ForeignKey(User,
            on_delete=models.CASCADE
            )
    company_name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    job_link = models.URLField(blank=True)
    application_date = models.DateField()
    deadline = models.DateField(
    null=True,
    blank=True
    )
    status = models.CharField(default="APPLIED",choices=STATUS_CHOICES, max_length=20)
    priority = models.CharField(default="MEDIUM",choices=PRIORITY_CHOICES, max_length=10)
    resume_version = models.CharField(max_length=100, blank=True)
    interview_date = models.DateTimeField(null=True,
    blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    company_logo = models.ImageField(
    upload_to="company_logos/",
    blank=True,
    null=True
    )
    class Meta:
        ordering = ["-created_at"]
    def __str__(self):
        return (f"{self.company_name} - {self.role}")
    

    