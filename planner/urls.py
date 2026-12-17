from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('planner/', views.trip_planner, name='trip_planner'),
]