# trips/urls.py
from django.urls import path
from .views import UserTripsView, TripDetailView

urlpatterns = [
    path("my-trips/", UserTripsView.as_view(), name="my_trips"),
    path("my-trips/<int:pk>/", TripDetailView.as_view(), name="trip_detail"),
]
