from rest_framework import serializers 

from course.models import Course

from module.models import Module
from module.serializers import ModuleSerializer

class CourseSerializer(serializers.ModelSerializer):

    trainer = serializers.StringRelatedField()

    modules = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Course

        fields = "__all__"

        read_only_fields = ["id","created_date","trainer"]

    def get_modules(self,obj):

        module_objects = Module.objects.filter(course=obj)

        serializer_instance = ModuleSerializer(module_objects,many=True)

        return serializer_instance.data