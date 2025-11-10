from rest_framework import generics, permissions, filters
from .models import Trip
from .serializers import TripSerializer
from django_filters.rest_framework import DjangoFilterBackend

class UserTripsView(generics.ListCreateAPIView):
    serializer_class = TripSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["destination", "status", "start_date"]  # example
    search_fields = ["destination", "hotel_name", "notes"]
    ordering_fields = ["start_date", "created_at"]

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TripDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TripSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Trip.objects.filter(user=self.request.user)
