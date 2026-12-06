from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework.serializers import ValidationError

from course.models import Course

from module.models import Module
from module.serializers import ModuleSerializer
from module.permissions import IsCourseOwner,IsEnrolledStudent

from datetime import datetime,timedelta

# Create your views here.
class ModuleCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsCourseOwner]

    def post(self,request,pk=None):

        course_id = pk


        #VALIDATION If module is adding to an existing course
        try:
            course_object  = Course.objects.get(id=course_id)

        except Course.DoesNotExist:

            raise ValidationError("COURSE DOESN'T EXIST")
            
        form_data = request.data

        serializer_instance = ModuleSerializer(data=form_data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            last_module_object = Module.objects.filter(course=course_object).last()

            if last_module_object:

                cleaned_data["module_number"]=last_module_object.module_number +1

            else:

                cleaned_data["module_number"] = 1

            instance = Module.objects.create(**cleaned_data,course=course_object)

            serializer_instance = ModuleSerializer(instance)

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class ModuleRetrieveView(RetrieveAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsEnrolledStudent]

    serializer_class = ModuleSerializer

    queryset = Module.objects.all()

class ModuleUpdateDeleteView(UpdateAPIView,DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsCourseOwner]

    serializer_class = ModuleSerializer
    
    queryset = Module.objects.all()