from django.contrib import admin

from .models import Attraction


@admin.register(Attraction)
class AttractionAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "category", "is_featured")
    list_filter = ("city", "category", "is_featured")
    search_fields = ("name", "city", "region", "description")
