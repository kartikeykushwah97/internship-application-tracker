from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):

    class Meta:
        model = Application

        fields = [
            "company_name",
            "role",
            "location",
            "job_link",
            "application_date",
            "deadline",
            "status",
            "priority",
            "resume_version",
            "interview_date",
            "notes",
            "company_logo",
        ]

        widgets = {
            "company_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Google"
            }),

            "role": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Software Engineer Intern"
            }),

            "location": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Bangalore"
            }),

            "job_link": forms.URLInput(attrs={
                "class": "form-control"
            }),

            "application_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "deadline": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),

            "priority": forms.Select(attrs={
                "class": "form-select"
            }),

            "resume_version": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Resume v2"
            }),

            "interview_date": forms.DateTimeInput(attrs={
                "class": "form-control",
                "type": "datetime-local"
            }),

            "notes": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "company_logo": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }