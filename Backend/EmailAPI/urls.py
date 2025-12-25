from django.urls import path
from . import views


urlpatterns = [
    path('home/', views.home),
    path('read/', views.read),
    path('send/', views.send),
    path('availability/', views.availability),
    path('schedule/', views.schedule),
]






