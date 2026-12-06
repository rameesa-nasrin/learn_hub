from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

<<<<<<< HEAD

=======
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36
class User(AbstractUser):

    ROLE_CHOICES = [
        ("trainer","trainer"),
        ("student","student"),
        ("admin","admin")
    ]

    phone = models.CharField(max_length=12,unique=True)

    role = models.CharField(max_length=100,choices=ROLE_CHOICES,default="student")

<<<<<<< HEAD
    def __str__(self):

        return self.username


=======
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36
class StudentProfile(models.Model):

    skills = models.CharField(max_length=200,null=True) 

    qualification = models.CharField(max_length=200,null=True)

    passout_year = models.CharField(max_length=20,null=True)

    github_url = models.URLField(null=True)

    linkedin_url = models.URLField(null=True)

<<<<<<< HEAD
    student = models.OneToOneField(User,on_delete=models.CASCADE,related_name='student')
=======
    student = models.OneToOneField(User,on_delete=models.CASCADE,related_name="student")
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36


class TrainerProfile(models.Model):

<<<<<<< HEAD
    qualification = models.CharField(max_length=100,null=True)

    experience = models.CharField(max_length=100,null=True)

    trainer = models.OneToOneField(User,on_delete=models.CASCADE,related_name='trainer')
=======
    qualification = models.CharField(max_length=100)

    experience = models.PositiveIntegerField()

    skills = models.CharField(max_length=100)

    trainer = models.OneToOneField(User,on_delete=models.CASCADE,related_name="trainer")
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36


from django.db.models.signals import post_save

def create_student_profile(sender,instance,created,*args,**kwargs):

    if created and instance.role == "student":

        StudentProfile.objects.create(student=instance)

<<<<<<< HEAD
post_save.connect(create_student_profile,sender=User)
=======
    post_save.connect(create_student_profile,sender=User)
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36


def create_trainer_profile(sender,instance,created,*args,**kwargs):

    if created and instance.role == "trainer":

        TrainerProfile.objects.create(trainer=instance)

<<<<<<< HEAD
post_save.connect(create_trainer_profile,sender=User)


=======
    post_save.connect(create_student_profile,sender=User)
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36
