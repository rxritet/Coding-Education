from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=255, null=False, blank=False)
    surname = models.CharField(max_length=255, null=False, blank=False)
    major = models.CharField(max_length=255, null=False, blank=False)
    year_of_study = models.IntegerField(null=False, blank=False)
    faculty = models.CharField(max_length=255, null=False, blank=False)

    def __str__(self):
        return f"{self.name}"