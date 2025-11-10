from django.urls import path
from .views import ReviewListCreateView, ReviewDetailView

urlpatterns = [
    path("my-reviews/", ReviewListCreateView.as_view(), name="my_reviews"),
    path("my-reviews/<int:pk>/", ReviewDetailView.as_view(), name="review_detail"),
]
