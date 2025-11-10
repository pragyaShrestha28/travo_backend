from django.db import models


class Attraction(models.Model):
    CATEGORY_SIGHTSEEING = "sightseeing"
    CATEGORY_ADVENTURE = "adventure"
    CATEGORY_CULTURAL = "cultural"
    CATEGORY_SPIRITUAL = "spiritual"
    CATEGORY_NATURE = "nature"

    CATEGORY_CHOICES = [
        (CATEGORY_SIGHTSEEING, "Sightseeing"),
        (CATEGORY_ADVENTURE, "Adventure"),
        (CATEGORY_CULTURAL, "Cultural"),
        (CATEGORY_SPIRITUAL, "Spiritual"),
        (CATEGORY_NATURE, "Nature & Wildlife"),
    ]

    name = models.CharField(max_length=255)
    city = models.CharField(max_length=120)
    region = models.CharField(max_length=120, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    highlights = models.TextField(blank=True, help_text="Short bullet-style highlights separated by newline.")
    best_time_to_visit = models.CharField(max_length=120, blank=True)
    travel_tips = models.TextField(blank=True)
    image_url = models.URLField(blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["city", "name"]
        verbose_name = "Attraction"
        verbose_name_plural = "Attractions"

    def __str__(self):
        return f"{self.name} ({self.city})"
