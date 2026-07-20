from django.db import models

# Create your models here.
class Student (models.Model):
    student_name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    address = models.TextField()
    birth_date = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.student_name