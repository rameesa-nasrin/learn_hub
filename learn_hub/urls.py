"""
URL configuration for learn_hub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
<<<<<<< HEAD
from django.urls import path,include
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework.authtoken.views import ObtainAuthToken



urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/',include("accounts.urls")),
    path('jwt/token/',TokenObtainPairView.as_view()),
    path('jwt/token/refresh/',TokenRefreshView.as_view()),

    path('token/',ObtainAuthToken.as_view()),
    path('course/',include("course.urls")),
    path('module/',include("module.urls")),
    path('lesson/',include("lesson.urls")),
    path('enrollments/',include("enrollment.urls"))
    
=======
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
>>>>>>> 243e14044dd6d92e6d23979bd984419005034e36
]
