from django.urls import path

from course.views import CourseCreateView,CourseListView

from course.views import CourseRetrieveUpdateDeleteView

urlpatterns = [
    path('add/',CourseCreateView.as_view()),

    path('list/',CourseListView.as_view()),

    path('id/<int:pk>/',CourseRetrieveUpdateDeleteView.as_view()),
    
]