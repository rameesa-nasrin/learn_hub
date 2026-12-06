from rest_framework.permissions import BasePermission

from enrollment.models import Enrollment

class IsCourseOwner(BasePermission):

    def has_object_permission(self, request, view, obj):

        return obj.course.trainer == request.user

class IsEnrolledStudent(BasePermission):

    def has_object_permission(self, request, view, obj):
        
        return Enrollment.objects.filter(student=request.user,course=obj.course,status='approved').exists()