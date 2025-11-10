from django.contrib import admin
from .models import Hotel

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "rating")
    search_fields = ("name", "city")
    list_filter = ("city", "rating")
