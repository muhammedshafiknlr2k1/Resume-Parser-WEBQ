from django.db import models
from django.db import models


class Resume(models.Model):
    file = models.FileField(upload_to='resumes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
    
    from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    skills = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Education(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="educations")
    degree = models.CharField(max_length=200)
    college = models.CharField(max_length=200, blank=True, null=True)
    batch = models.CharField(max_length=50, blank=True, null=True)
    cgpa = models.CharField(max_length=10, blank=True, null=True)


class Experience(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="experiences")
    company = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    start_date = models.CharField(max_length=20, blank=True, null=True)
    end_date = models.CharField(max_length=20, blank=True, null=True)
