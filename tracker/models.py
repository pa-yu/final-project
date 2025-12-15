from django.db import models
from django.utils import timezone

class Company(models.Model):
   name = models.CharField(max_length=255)
   website = models.URLField(blank=True)

   def __str__(self):
       return self.name

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = "APPLIED", "Applied"
        ONLINESTEP = "ONLINESTEP", "Online Step"
        INTERVIEW = "INTERVIEW", "Interview"
        OFFER = "OFFER", "Offer"
        REJECTED = "REJECTED", "Rejected"
        WITHDRAWN = "WITHDRAWN", "Withdrawn"

    
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="applications")
    title = models.CharField(max_length=255)
    date_applied = models.DateField(default=timezone.now, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date_applied", "-created_at"]

    def __str__(self) -> str:
        return f"{self.company} - {self.title} status: {self.status}"