from django.urls import path
from . import views

urlpatterns = [
     path('', views.dashboard),
    path('jarvis/', views.jarvis),
    path('attendance/', views.get_attendance),
    path('expenses/', views.get_expenses),
    path('tomorrow/', views.get_tomorrow),
    path('exams/', views.get_exams),
]