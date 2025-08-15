# events/urls.py
# 2025-08-13 — app routes

from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
]
