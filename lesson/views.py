from django.shortcuts import render
from rest_framework import authentication,permissions
from rest_framework.views import APIView
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from module.models import Module

from lesson.permissions import IsModuleOwner,IsEnrolledStudent
from lesson.serializers import LessonSerializer
from lesson.models import Lesson

# Create your views here.
class LessonCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsModuleOwner]

    def post(self,request,pk):

        module_id = pk

        try:

            module_object = Module.objects.get(id=module_id)

        except Module.DoesNotExist:

            raise serializers.ValidationError("Module doesn't exist")

        form_data = request.data

        serializer_instance = LessonSerializer(data=form_data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance._validated_data

            last_lesson_object = Lesson.objects.filter(module=module_object).last()

            if last_lesson_object:

                cleaned_data["lesson_number"] = last_lesson_object.lesson_number + 1

            else:

                cleaned_data["lesson_number"] = 1

            instance = Lesson.objects.create(**cleaned_data,module=module_object)

            serializer_instance = LessonSerializer(instance)

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class LessonRetrieveView(RetrieveAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsEnrolledStudent|IsModuleOwner]

    serializer_class = LessonSerializer

    queryset = Lesson.objects.all()

class LessonUpdateDeleteView(UpdateAPIView,DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [IsModuleOwner]

    serializer_class = LessonSerializer

    queryset = Lesson.objects.all()


