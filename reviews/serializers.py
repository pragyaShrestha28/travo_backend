from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    rating = serializers.IntegerField(min_value=1, max_value=10)
    class Meta:
        model = Review
        fields = ['id', 'trip', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']
