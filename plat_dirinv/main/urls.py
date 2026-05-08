from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('production/', views.production, name='production'),
    path('innovation/', views.innovation, name='innovation'),
    path('projects/', views.projects, name='projects'),
    path('research/', views.research, name='research'),
]