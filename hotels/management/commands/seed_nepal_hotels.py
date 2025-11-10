from django.core.management.base import BaseCommand
from hotels.models import Hotel

NEPAL_HOTELS = [
    {
        "name": "Hotel Yak & Yeti",
        "city": "Kathmandu",
        "rating": 9,
        "number_of_bookings": 1280,
        "address": "Durbar Marg, Kathmandu",
        "image_url": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Hyatt Regency Kathmandu",
        "city": "Kathmandu",
        "rating": 9,
        "number_of_bookings": 980,
        "address": "Taragaon, Boudha, Kathmandu",
        "image_url": "https://images.unsplash.com/photo-1542317854-0d6de2303d4c?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Hotel Shambala",
        "city": "Kathmandu",
        "rating": 8,
        "number_of_bookings": 740,
        "address": "Bansbari, Kathmandu",
        "image_url": "https://images.unsplash.com/photo-1542314831-068cd1dbfeeb?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Temple Tree Resort & Spa",
        "city": "Pokhara",
        "rating": 9,
        "number_of_bookings": 860,
        "address": "Gaurighat, Lakeside, Pokhara",
        "image_url": "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Fish Tail Lodge",
        "city": "Pokhara",
        "rating": 8,
        "number_of_bookings": 650,
        "address": "Lakeside, Pokhara",
        "image_url": "https://images.unsplash.com/photo-1551882547-ff40c63fe5fa?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Meghauli Serai, A Taj Safari",
        "city": "Chitwan",
        "rating": 9,
        "number_of_bookings": 540,
        "address": "Meghauli, Chitwan National Park",
        "image_url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Hotel Mystic Mountain",
        "city": "Nagarkot",
        "rating": 8,
        "number_of_bookings": 700,
        "address": "Nagarkot",
        "image_url": "https://images.unsplash.com/photo-1501117716987-c8e1ecb21071?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "name": "Dwarika's Hotel",
        "city": "Kathmandu",
        "rating": 10,
        "number_of_bookings": 1120,
        "address": "Battisputali, Kathmandu",
        "image_url": "https://images.unsplash.com/photo-1584132869994-873f23f46166?auto=format&fit=crop&w=1200&q=80",
    },
]

class Command(BaseCommand):
    help = "Seed sample hotel data for Nepal"

    def handle(self, *args, **options):
        created = 0
        for item in NEPAL_HOTELS:
            obj, was_created = Hotel.objects.get_or_create(
                name=item["name"],
                defaults={
                    "city": item["city"],
                    "rating": item["rating"],
                    "number_of_bookings": item["number_of_bookings"],
                    "address": item["address"],
                    "image_url": item.get("image_url", ""),
                },
            )
            if was_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded Nepal hotels. Created: {created}, total: {Hotel.objects.count()}"))


