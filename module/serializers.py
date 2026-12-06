from rest_framework import serializers
from module.models import Module



class ModuleSerializer(serializers.ModelSerializer):

    course = serializers.StringRelatedField()

    class Meta:

        model = Module

        fields = "__all__"

        read_only_fields = ["id","module_number","created_date"]

    

        