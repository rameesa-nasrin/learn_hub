from django.urls import path
from module.views import ModuleCreateView,ModuleRetrieveView,ModuleUpdateDeleteView
urlpatterns = [

    path('add/<int:pk>/',ModuleCreateView.as_view()),

    path('get/<int:pk>/',ModuleRetrieveView.as_view()),

    path('update/<int:pk>/',ModuleUpdateDeleteView.as_view()),

    path('delete/<int:pk>/',ModuleUpdateDeleteView.as_view()),


]