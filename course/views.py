from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

from course.serializers import CourseSerializer
from course.models import Course
from course.permissions import IsOwner

from accounts.permissions import IsTrainer

from datetime import time,timedelta,datetime

#Create your views here.
class CourseCreateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsTrainer]

    def post(self,request):

        form_data = request.data

        serializer_instance = CourseSerializer(data=form_data)

        if serializer_instance.is_valid():

            # today = datetime.today().date()

            cleaned_data = serializer_instance.validated_data
            
            instance = Course.objects.create(**cleaned_data,created_date=datetime.today().date(),trainer=request.user)

            serializer_instance = CourseSerializer(instance)

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)


class CourseListView(APIView):

    authentication_classes = [authentication.BasicAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):

        instance = Course.objects.all()

        serializer_instance = CourseSerializer(instance,many=True)

        return Response(data=serializer_instance.data)

class CourseRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated,IsOwner]

    serializer_class = CourseSerializer

    queryset = Course.objects.all()




    


