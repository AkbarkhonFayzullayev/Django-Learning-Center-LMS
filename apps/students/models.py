from django.db import models
from apps.academics.models import Subject
from django.core.validators import RegexValidator


class Student(models.Model):
    first_name = models.CharField(max_length=25)
    last_name = models.CharField(max_length=35)
    phone_number = models.CharField(
            max_length=20,
            unique=True,
            validators=[RegexValidator(regex=r'^\+?[0-9]{10,15}$', message="Enter phone number")]
        )
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='students_photos/', blank=True, null=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"