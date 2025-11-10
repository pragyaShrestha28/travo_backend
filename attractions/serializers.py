from rest_framework import serializers

from .models import Attraction


class AttractionSerializer(serializers.ModelSerializer):
    highlights = serializers.SerializerMethodField()
    travel_tips = serializers.SerializerMethodField()

    class Meta:
        model = Attraction
        fields = [
            "id",
            "name",
            "city",
            "region",
            "category",
            "description",
            "highlights",
            "best_time_to_visit",
            "travel_tips",
            "image_url",
            "latitude",
            "longitude",
            "is_featured",
        ]

    def get_highlights(self, obj):
        return [line.strip() for line in obj.highlights.splitlines() if line.strip()]

    def get_travel_tips(self, obj):
        return [line.strip() for line in obj.travel_tips.splitlines() if line.strip()]


