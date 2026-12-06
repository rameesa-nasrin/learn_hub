from django.db import models
from accounts.models import User
from course.models import Course

# Create your models here.
class Enrollment(models.Model):

    STATUS_CHOICES = [
        ("pending","pending"),
        ("approved","approved"),
        ("rejected","rejected"),
        ("cancelled","cancelled"),
        ("completed","completed")
    ]

    student = models.ForeignKey(User,on_delete=models.CASCADE)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    enrolled_at = models.DateField(auto_now_add=True)

    status = models.CharField(max_length= 100,null=True,choices=STATUS_CHOICES,default="pending")

