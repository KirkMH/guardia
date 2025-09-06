from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.page, name='page'),
    path('patient/<int:patient_id>/', views.patient_info, name='patient_info'),
]
