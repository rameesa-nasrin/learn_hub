from rest_framework.permissions import BasePermission

class IsCourseTrainer(BasePermission):

    def has_object_permission(self, request, view, obj):
        
        return request.course.trainer == request.user