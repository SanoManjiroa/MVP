# your_app/urls.py
from django.urls import path
from .views import post

urlpatterns = [
    path('', post, name='post'),
]