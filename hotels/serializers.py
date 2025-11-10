# hotels/serializers.py
from rest_framework import serializers
from .models import Hotel  # Import the model ONLY

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'
