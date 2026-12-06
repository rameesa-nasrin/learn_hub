from django.db import models

from module.models import Module

# Create your models here.
class Lesson(models.Model):

    title = models.CharField(max_length=100)

    description = models.TextField(max_length=100)

    video_url = models.URLField(null=True)

    content = models.TextField(max_length=100)

    duration = models.CharField(max_length=100)

    lesson_number = models.IntegerField(editable=False,null=True)

    module = models.ForeignKey(Module,on_delete=models.CASCADE)

    created_at = models.DateField(auto_now_add=True)

    def __str__(self):

        return self.title

