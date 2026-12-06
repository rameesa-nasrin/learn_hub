from rest_framework import serializers
from enrollment.models import Enrollment

class EnrollmentSerializer(serializers.ModelSerializer):

    student = serializers.StringRelatedField() 

    class Meta:

        model = Enrollment

        fields = "__all__"

        read_only_fields = ["id"]

    