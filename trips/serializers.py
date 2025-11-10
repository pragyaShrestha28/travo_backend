
from rest_framework import serializers
from .models import Trip
from datetime import date

class TripSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Trip
        fields = [
            "id", "user", "title", "destination", "start_date", "end_date",
            "number_of_people", "hotel_name", "notes", "status",
            "created_at", "updated_at"
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]

    def validate(self, attrs):
        start = attrs.get("start_date") or getattr(self.instance, "start_date", None)
        end = attrs.get("end_date") or getattr(self.instance, "end_date", None)

        if start and end and start > end:
            raise serializers.ValidationError("start_date must be before or equal to end_date.")

        # Allow past dates for flexibility; frontend can warn users as needed.
        return attrs
