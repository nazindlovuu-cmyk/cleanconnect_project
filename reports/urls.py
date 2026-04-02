from django.urls import path

from . import views

urlpatterns = [
    path('', views.reports_dashboard, name='reports_dashboard'),
    path('new/', views.report_create, name='report_create'),
]
