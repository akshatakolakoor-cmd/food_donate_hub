from django.urls import path
from . import views

urlpatterns = [
    path('', views.donate, name='donate'),
    path('success/', views.success, name='success'),
    path('donations/', views.donations_list, name='donations_list'),
]
