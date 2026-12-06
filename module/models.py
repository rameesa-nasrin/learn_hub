from django.db import models

# Create your models here.



from course.models import Course

# Create your models here.
class Module(models.Model):

    title = models.CharField(max_length=100)

    description = models.TextField(max_length=100)

    module_number = models.PositiveIntegerField(editable=False,null=True)

    course = models.ForeignKey(Course,on_delete=models.CASCADE)

    created_date = models.DateField(auto_now_add=True)

    def __str__(self):

        return self.title

    # def save(self,*args,**kwargs):

    #     last_module_object = Module.objects.filter(course=self.course).last()

    #     if last_module_object:

    #         self.module_number = last_module_object.module_number+1

    #     else:

    #         self.module_number = 1

    #     return super().save(*args, **kwargs)