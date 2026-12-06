from django.urls import path
from lesson.views import LessonCreateView,LessonUpdateDeleteView,LessonRetrieveView

urlpatterns = [

    path('add/<int:pk>/',LessonCreateView.as_view()),

    path('get/<int:pk>/',LessonRetrieveView.as_view()),

    path('update/<int:pk>/',LessonUpdateDeleteView.as_view()),

]