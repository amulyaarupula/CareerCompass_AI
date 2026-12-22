from django.db import models

class StudentProfile(models.Model):
    name = models.CharField(max_length=120, default="Student")
    degree = models.CharField(max_length=120, default="B.Tech")
    branch = models.CharField(max_length=120, default="Computer Science")
    year = models.CharField(max_length=40, default="2nd Year")
    interests = models.TextField(blank=True, help_text="Comma-separated interests")
    skills = models.TextField(blank=True, help_text="Comma-separated skills")
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)
    resume_text = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
