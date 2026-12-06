from django.urls import path

from accounts.views import AdminCreateView,StudentCreateView,TrainerCreateView
from accounts.views import StudentProfileUpdateView,TrainerProfileUpdateView
from accounts.views import StudentProfileDetailView,TrainerProfileDetailView

from rest_framework_simplejwt .views import TokenObtainPairView
from rest_framework_simplejwt .views import TokenRefreshView


urlpatterns=[

    path('admin/',AdminCreateView.as_view()),

    path('student/',StudentCreateView.as_view()),

    path('trainer/',TrainerCreateView.as_view()),

    path('student/profile/complete/',StudentProfileUpdateView.as_view()),

    path('trainer/profile/complete/',TrainerProfileUpdateView.as_view()),

    path('jwt/token/',TokenObtainPairView.as_view()),

    path('jwt/token/refresh/',TokenRefreshView.as_view()),

    path('student/me/',StudentProfileDetailView.as_view()),

    path('trainer/me/',TrainerProfileDetailView.as_view()),

]
