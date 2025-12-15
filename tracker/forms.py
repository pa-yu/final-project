from django import forms
from .models import Application

class ApplicationForm(forms.ModelForm):
    company_name = forms.CharField(
        label="Company",
        max_length=255,
    )

    class Meta:
        model = Application
        fields = ["company_name", "title", "date_applied", "status", "notes"]
        widgets = {
            "date_applied": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 4}),
        }
