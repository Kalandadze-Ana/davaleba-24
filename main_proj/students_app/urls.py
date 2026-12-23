from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_view, name='student'),
    path('success/', views.success, name='success'),
]