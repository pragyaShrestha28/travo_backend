from rest_framework import generics, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from .models import Hotel
from .serializers import HotelSerializer
import math
from trips.models import Trip

# Haversine formula to calculate distance in km
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth radius in km
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2*math.asin(math.sqrt(a))
    return R * c

# -----------------------------
# List & Create Hotels
# -----------------------------
class HotelListView(generics.ListCreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "city", "address"]
    ordering_fields = ["rating", "number_of_bookings", "name"]
    ordering = ["-rating"]

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAdminUser()]
        return [AllowAny()]

# -----------------------------
# Retrieve, Update, Delete Hotel
# -----------------------------
class HotelDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelSerializer

# -----------------------------
# Nearby Hotels
# -----------------------------
class NearbyHotelsView(APIView):
    def get(self, request):
        city = request.query_params.get('city')
        lat = request.query_params.get('lat')
        lon = request.query_params.get('lon')
        radius = float(request.query_params.get('radius', 10))  # default 10 km

        hotels = Hotel.objects.all()
        nearby = []

        for hotel in hotels:
            # Use lat/lon if provided and available on model
            hotel_lat = getattr(hotel, "latitude", None)
            hotel_lon = getattr(hotel, "longitude", None)
            if lat and lon and hotel_lat is not None and hotel_lon is not None:
                distance = haversine(float(lat), float(lon), float(hotel_lat), float(hotel_lon))
                if distance <= radius:
                    nearby.append({
                        "id": hotel.id,
                        "name": hotel.name,
                        "city": hotel.city,
                        "latitude": hotel_lat,
                        "longitude": hotel_lon,
                        "rating": getattr(hotel, 'rating', None),
                        "number_of_bookings": getattr(hotel, 'number_of_bookings', None),
                        "distance_km": round(distance, 2)
                    })
            # Fallback: filter by city
            elif city and hotel.city and hotel.city.lower() == city.lower():
                nearby.append({
                    "id": hotel.id,
                    "name": hotel.name,
                    "city": hotel.city,
                    "latitude": hotel_lat,
                    "longitude": hotel_lon,
                    "rating": getattr(hotel, 'rating', None),
                    "number_of_bookings": getattr(hotel, 'number_of_bookings', None),
                })

        # Sort by distance if lat/lon given
        if lat and lon:
            nearby_sorted = sorted(nearby, key=lambda x: x['distance_km'])
        else:
            nearby_sorted = nearby

        return Response({"count": len(nearby_sorted), "hotels": nearby_sorted})

# -----------------------------
# Recommended Hotels
# -----------------------------
class RecommendedHotelsView(APIView):
    def get(self, request):
        # Top 5 hotels sorted by rating, then number of bookings
        hotels = Hotel.objects.order_by('-rating', '-number_of_bookings')[:5]
        serializer = HotelSerializer(hotels, many=True)
        return Response(serializer.data)

# -----------------------------
# Personalized Recommendations (simple heuristic)
# -----------------------------
class PersonalizedRecommendationsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        # Gather user's past trip cities (lowercased)
        user_trip_cities = set(
            Trip.objects.filter(user=user)
            .exclude(hotel_name__isnull=True)
            .values_list("destination", flat=True)
        )
        user_trip_cities = {str(c).lower() for c in user_trip_cities if c}

        # Score hotels by: 0.6*normalized_rating + 0.3*normalized_bookings + 0.1*city_match
        hotels = list(Hotel.objects.all())
        if not hotels:
            return Response([])

        max_rating = max((h.rating or 0) for h in hotels) or 1
        max_bookings = max((h.number_of_bookings or 0) for h in hotels) or 1

        scored = []
        for h in hotels:
            rating_component = (h.rating or 0) / max_rating  # 0..1
            bookings_component = (h.number_of_bookings or 0) / max_bookings  # 0..1
            city_match = 1.0 if (h.city or "").lower() in user_trip_cities else 0.0
            score = 0.6 * rating_component + 0.3 * bookings_component + 0.1 * city_match
            scored.append((score, h))

        scored.sort(key=lambda t: t[0], reverse=True)
        top = [h for _, h in scored[:5]]
        serializer = HotelSerializer(top, many=True)
        return Response(serializer.data)
