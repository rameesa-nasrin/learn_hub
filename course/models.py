from django.db import models

from accounts.models import User

# Create your models here.
class Course(models.Model):

    COURSE_LEVEL_CHOICES = [
        ("beginner","beginner"),
        ("advanced","advanced"),
        ("Intermediate","Intermediate")
    ]

    COURSE_STATUS_CHOICES = [
        ("draft","draft"),
        ("published","published"),
        ("archived","archived")
    ]

    title = models.CharField(max_length=100)

    description = models.TextField(max_length=100)

    thumbnail = models.ImageField(upload_to="course_thumbnails/",null=True)

    duration = models.CharField(max_length=100)

    course_level = models.CharField(max_length=100,choices=COURSE_LEVEL_CHOICES)

    course_status = models.CharField(max_length=100,choices=COURSE_STATUS_CHOICES)

    created_date = models.DateField(null=True,auto_now_add=True)

    trainer = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):

        return self.title
