from django.urls import path

from .views import (
    AttractionListView,
    AttractionDetailView,
    FeaturedAttractionsView,
    AttractionAdminListCreateView,
    AttractionAdminDetailView,
)


urlpatterns = [
    path("", AttractionListView.as_view(), name="attraction_list"),
    path("featured/", FeaturedAttractionsView.as_view(), name="attraction_featured"),
    path("<int:pk>/", AttractionDetailView.as_view(), name="attraction_detail"),
    path("manage/", AttractionAdminListCreateView.as_view(), name="attraction_admin_list"),
    path("manage/<int:pk>/", AttractionAdminDetailView.as_view(), name="attraction_admin_detail"),
]


