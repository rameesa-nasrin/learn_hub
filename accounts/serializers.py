from rest_framework.serializers import ModelSerializer
<<<<<<< HEAD
from rest_framework import serializers

from accounts.models import User,StudentProfile,TrainerProfile

=======

from accounts.models import User
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36

class UserSerializer(ModelSerializer):

    class Meta:

        model = User

<<<<<<< HEAD
        fields = ["id","username","email","password","phone","role"]

    
class StudentProfileSerializer(ModelSerializer):

    student = serializers.StringRelatedField()

    class Meta:

        model = StudentProfile

        fields =  "__all__"

        read_only_fields = ["id","student"]

class TrainerProfileSerializer(ModelSerializer):

    class Meta:

        model = TrainerProfile

        fields = "__all__"

        read_only_fields = ["id","trainer"]
=======
        fields = ["id","username","password","email","password","phone","role"]

        
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36
