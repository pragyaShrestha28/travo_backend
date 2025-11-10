from django.db import models

class Hotel(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=50)
    rating = models.IntegerField()
    number_of_bookings = models.IntegerField(default=0)
    address = models.TextField(default="Not Provided")
    image_url = models.URLField(blank=True)

    def __str__(self):
        return self.name
