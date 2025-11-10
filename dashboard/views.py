# dashboard/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.utils.timezone import now
from django.db.models import Count, Avg
from django.db.models.functions import ExtractMonth
from trips.models import Trip
from hotels.models import Hotel
from django.contrib.auth.models import User
from reviews.models import Review

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):
    """
    Returns dashboard data.
    Admin: overall stats, top hotels, popular destinations, recent trips/reviews.
    User: personal trips, upcoming trips, recent trips/reviews.
    """
    user = request.user

    # --- Admin Dashboard ---
    if user.is_staff or user.is_superuser:
        total_users = User.objects.count()
        total_trips = Trip.objects.count()
        total_hotels = Hotel.objects.count()

        # Top 5 popular destinations
        popular_destinations = Trip.objects.values('destination')\
                                           .annotate(count=Count('destination'))\
                                           .order_by('-count')[:5]

        # Top 5 rated hotels
        top_hotels = Hotel.objects.annotate(avg_rating=Avg('rating'))\
                                  .order_by('-avg_rating')[:5]

        # Recent trips (admin sees all)
        recent_trips = Trip.objects.select_related('user')\
                                   .order_by('-created_at')[:5]
        recent_trips_data = list(recent_trips.values(
            'id', 'user__username', 'destination', 'start_date', 'end_date', 'hotel_name', 'created_at'
        ))

        # Recent reviews (admin sees all)
        recent_reviews = Review.objects.select_related('user', 'trip')\
                                       .order_by('-created_at')[:5]
        recent_reviews_data = list(recent_reviews.values(
            'id',
            'user__username',
            'trip__destination',
            'trip__hotel_name',
            'rating',
            'comment',
            'created_at'
        ))

        # Bookings per month (analytics)
        bookings_per_month = Trip.objects.annotate(month=ExtractMonth('start_date'))\
                                         .values('month').annotate(count=Count('id')).order_by('month')

        data = {
            'role': 'admin',
            'total_users': total_users,
            'total_trips': total_trips,
            'total_hotels': total_hotels,
            'popular_destinations': list(popular_destinations),
            'top_hotels': list(top_hotels.values('name', 'avg_rating')),
            'recent_trips': recent_trips_data,
            'recent_reviews': recent_reviews_data,
            'bookings_per_month': list(bookings_per_month),
        }

    # --- User Dashboard ---
    else:
        total_trips = Trip.objects.filter(user=user).count()
        upcoming_trips = Trip.objects.filter(user=user, start_date__gte=now()).count()

        # Recent trips
        recent_trips = Trip.objects.filter(user=user).order_by('-created_at')[:5]
        recent_trips_data = list(recent_trips.values(
            'id', 'destination', 'start_date', 'end_date', 'hotel_name'
        ))

        # Recent reviews
        recent_reviews = Review.objects.filter(user=user).select_related('trip')\
                                       .order_by('-created_at')[:5]
        recent_reviews_data = list(recent_reviews.values(
            'id',
            'trip__destination',
            'trip__hotel_name',
            'rating',
            'comment',
            'created_at'
        ))

        data = {
            'role': 'user',
            'total_trips': total_trips,
            'upcoming_trips': upcoming_trips,
            'recent_trips': recent_trips_data,
            'recent_reviews': recent_reviews_data,
        }

    return Response(data)

@api_view(['GET'])
@permission_classes([AllowAny])
def public_stats(request):
    """
    Public lightweight stats for homepage.
    """
    total_users = User.objects.count()
    total_trips = Trip.objects.count()
    total_hotels = Hotel.objects.count()
    return Response({
        "users": total_users,
        "trips": total_trips,
        "hotels": total_hotels,
    })
