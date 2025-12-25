from django.urls import path
from . import views


urlpatterns = [
    path('home/', views.schedule_event),
]






