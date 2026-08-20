from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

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
    
    @property
    def status_badge_class(self):
        if self.status == "APPLIED":
            return "bg-primary"
        elif self.status == "INTERVIEW":
            return "bg-info"
        elif self.status == "ONLINE ASSESSMENT":
            return "bg-warning"
        elif self.status == "OFFER" or self.status == "ACCEPTED":
            return "bg-success"
        elif self.status == "REJECTED":
            return "bg-danger"
        elif self.status == "DECLINED":
            return "bg-secondary"
        
        return "bg-secondary"
    
    @property
    def days_until_deadline(self):
        
        if not self.deadline:
            return None
        
        today = timezone.localdate()
        
        return (self.deadline - today).days
        
    @property
    def time_until_interview(self):
        
        if not self.interview_date:
            return None
        
        now = timezone.now()
        
        return self.interview_date - now

    @property
    def interview_time_display(self):
        
        time_left = self.time_until_interview
        
        if time_left is None:
            return None
        
        
        total_seconds = int(time_left.total_seconds())
        
        if total_seconds <= 0:
            return "Interview Started"
        
        hours = total_seconds // 3600
        
        if hours < 24:
            
            if hours == 1:
                return "1 hour left"
            
            return f"{hours} hours left"
        
        days = total_seconds // 86400
        
        if days == 1:
            return "Tommorow"
        
        return f"{days} days left"
    
    