from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('portifolio-details/', views.portfolio_details, name='portifolio-details'),
    path('service-details/', views.service_details, name='service-details'),
]
