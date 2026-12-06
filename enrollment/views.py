from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import permissions,authentication
from rest_framework.response import Response
from rest_framework import serializers
from rest_framework.generics import ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView

from accounts.permissions import IsStudent

from course.models import Course

from enrollment.models import Enrollment
from enrollment.serializers import EnrollmentSerializer
from enrollment.permissions import IsCourseTrainer

# Create your views here.
class EnrollmentCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsStudent]

    def post(self,request):

        form_data  = request.data

        serializer_instance = EnrollmentSerializer(data=form_data)

        if serializer_instance.is_valid():

            cleaned_data = serializer_instance.validated_data

            student = cleaned_data.get("student")
            
            course = cleaned_data.get("course")
            
            if Enrollment.objects.filter(student=request.user,course=course).exists():
            
                raise serializers.ValidationError("you are already enrolled in this course.")

            else:

                instance = Enrollment.objects.create(**cleaned_data,student=request.user)

                serializer_instance = EnrollmentSerializer(instance)

                return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)


    
class EnrollmentListView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAdminUser]

    def get(self,request):

        instance = Enrollment.objects.all()

        serializer_instance = EnrollmentSerializer(instance,many=True)

        return Response(serializer_instance.data)

    

class EnrollmentRetrieveView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAdminUser|IsCourseTrainer]
    
    def get(self,request,pk=None):
    
        course_id = pk

        course_object = Course.objects.get(id=course_id)
    
        instance = Enrollment.objects.filter(course=course_object)
    
        serializer_instance = EnrollmentSerializer(instance,many=True)
    
        return Response(serializer_instance.data)

class EnrollmentUpdateView(UpdateAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAdminUser]

    serializer_class = EnrollmentSerializer

    queryset = Enrollment.objects.all()


class EnrollmentDeleteView(DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAdminUser]

    serializer_class = EnrollmentSerializer

    queryset = Enrollment.objects.all()