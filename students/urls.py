from django.urls import path
from .views import index, StudentAPI, StudentDetailAPI

urlpatterns = [
    path('', index),  # Render HTML
    path('api/students/', StudentAPI.as_view()),
    path('api/students/<int:pk>/', StudentDetailAPI.as_view()),
]
