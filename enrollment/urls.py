from django.urls import  path
from enrollment.views import EnrollmentCreateView,EnrollmentListView,EnrollmentRetrieveView,EnrollmentUpdateView,EnrollmentDeleteView

urlpatterns = [

    path('enroll/',EnrollmentCreateView.as_view()),

    path('all/',EnrollmentListView.as_view()),

    path('list/<int:pk>/',EnrollmentRetrieveView.as_view()),

    path('update/<int:pk>/',EnrollmentUpdateView.as_view()),

    path('delete/<int:pk>/',EnrollmentDeleteView.as_view()),

]