from rest_framework import generics, filters, permissions
from django_filters.rest_framework import DjangoFilterBackend

from .models import Attraction
from .serializers import AttractionSerializer


class AttractionListView(generics.ListAPIView):
    queryset = Attraction.objects.all()
    serializer_class = AttractionSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["city", "category", "is_featured"]
    search_fields = ["name", "city", "region", "description", "highlights"]
    ordering_fields = ["city", "name", "category"]
    ordering = ["city", "name"]


class AttractionDetailView(generics.RetrieveAPIView):
    queryset = Attraction.objects.all()
    serializer_class = AttractionSerializer
    permission_classes = [permissions.AllowAny]


class FeaturedAttractionsView(generics.ListAPIView):
    serializer_class = AttractionSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        city = self.request.query_params.get("city")
        qs = Attraction.objects.filter(is_featured=True)
        if city:
            qs = qs.filter(city__iexact=city)
        return qs.order_by("city", "name")[:6]


class AttractionAdminListCreateView(generics.ListCreateAPIView):
    queryset = Attraction.objects.all()
    serializer_class = AttractionSerializer
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["city", "category", "is_featured"]
    search_fields = ["name", "city", "region", "description", "highlights"]
    ordering_fields = ["city", "name", "category"]
    ordering = ["city", "name"]


class AttractionAdminDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Attraction.objects.all()
    serializer_class = AttractionSerializer
    permission_classes = [permissions.IsAdminUser]
