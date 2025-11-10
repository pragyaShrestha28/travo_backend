from django.urls import path
from .views import HotelListView, HotelDetailView, NearbyHotelsView, RecommendedHotelsView, PersonalizedRecommendationsView

urlpatterns = [
    path('', HotelListView.as_view(), name='hotel_list'),               # /hotels/
    path('<int:pk>/', HotelDetailView.as_view(), name='hotel_detail'),  # /hotels/1/
    path('nearby/', NearbyHotelsView.as_view(), name='nearby_hotels'),  # /hotels/nearby/?lat=...&lon=...&radius=10
    path('recommended/', RecommendedHotelsView.as_view(), name='recommended_hotels'),  # /hotels/recommended/
    path('recommended/personalized/', PersonalizedRecommendationsView.as_view(), name='recommended_hotels_personalized'),
]
