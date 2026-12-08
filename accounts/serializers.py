from rest_framework.serializers import ModelSerializer

from rest_framework import serializers

from accounts.models import User,StudentProfile,TrainerProfile

from accounts.models import User


class UserSerializer(ModelSerializer):

    class Meta:

        model = User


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

        fields = ["id","username","password","email","password","phone","role"]

        

