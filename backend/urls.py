from django.urls import path
from . import views


urlpatterns = [
    path('add/', views.project_create, name='project_create'),
]