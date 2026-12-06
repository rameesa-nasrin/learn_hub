from rest_framework.permissions import BasePermission
from enrollment.models import Enrollment
class IsModuleOwner(BasePermission):

    def has_object_permission(self, request, view, obj):
        return request.user == obj.module.course.trainer

class IsEnrolledStudent(BasePermission):

    def has_object_permission(self, request, view, obj):
        
        return Enrollment.objects.filter(student=request.user,course=obj.module.course,status='approved').exists()