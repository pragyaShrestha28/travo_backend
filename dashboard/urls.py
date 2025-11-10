# dashboard/urls.py
from django.urls import path
from .views import dashboard, public_stats

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('public/', public_stats, name='public_stats'),
]
