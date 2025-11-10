from django.core.management.base import BaseCommand

from attractions.models import Attraction


ATTRACTIONS = [
    {
        "name": "Pashupatinath Temple",
        "city": "Kathmandu",
        "region": "Bagmati Province",
        "category": "spiritual",
        "description": "UNESCO World Heritage Site and one of the holiest Hindu temples dedicated to Lord Shiva.",
        "highlights": "Witness evening aarti on the Bagmati River\nSacred cremation ghats\nVibrant spiritual ambience",
        "best_time_to_visit": "October to March",
        "travel_tips": "Dress modestly\nPhotography restricted inside the main temple\nHire a local guide for deeper insights",
        "image_url": "https://images.unsplash.com/photo-1580202434056-7bc77119bc4b",
        "latitude": 27.7104,
        "longitude": 85.3480,
        "is_featured": True,
    },
    {
        "name": "Swayambhunath Stupa",
        "city": "Kathmandu",
        "region": "Bagmati Province",
        "category": "spiritual",
        "description": "Iconic Buddhist stupa perched on a hilltop offering panoramic views of Kathmandu Valley.",
        "highlights": "Prayer wheels and fluttering flags\nFriendly monkeys\nSunset views over the valley",
        "best_time_to_visit": "Sunrise or sunset",
        "travel_tips": "Climb the 365 steps for the classic entrance\nCarry water\nRespect local customs",
        "image_url": "https://images.unsplash.com/photo-1544986581-efac024faf62",
        "latitude": 27.7149,
        "longitude": 85.2900,
        "is_featured": True,
    },
    {
        "name": "Boudhanath Stupa",
        "city": "Kathmandu",
        "region": "Bagmati Province",
        "category": "spiritual",
        "description": "One of the largest spherical stupas in the world, a centre of Tibetan Buddhism in Nepal.",
        "highlights": "Circumambulate with pilgrims\nRooftop cafes with stupa views\nButter lamp lighting",
        "best_time_to_visit": "Evenings for butter lamp ceremonies",
        "travel_tips": "Walk clockwise around the stupa\nTry Tibetan momos from nearby eateries",
        "image_url": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
        "latitude": 27.7215,
        "longitude": 85.3616,
        "is_featured": True,
    },
    {
        "name": "Pokhara Lakeside",
        "city": "Pokhara",
        "region": "Gandaki Province",
        "category": "nature",
        "description": "Laid-back tourist district on the shores of Phewa Lake with mountain views and cafes.",
        "highlights": "Boating on Phewa Lake\nParagliding launch sites\nHimalayan sunset views",
        "best_time_to_visit": "September to November",
        "travel_tips": "Rent a boat in early morning for reflections\nCarry light jacket for evening breeze",
        "image_url": "https://images.unsplash.com/photo-1545127398-14699f92334f",
        "latitude": 28.2096,
        "longitude": 83.9856,
        "is_featured": True,
    },
    {
        "name": "Sarangkot Viewpoint",
        "city": "Pokhara",
        "region": "Gandaki Province",
        "category": "nature",
        "description": "Popular viewpoint offering sunrise vistas over Annapurna and Dhaulagiri ranges.",
        "highlights": "Golden sunrise over the Himalayas\nParagliding launches\nVillage walks",
        "best_time_to_visit": "Clear mornings (Oct-Dec, Mar-May)",
        "travel_tips": "Start before dawn for best sunrise spot\nCarry a flashlight for steps",
        "image_url": "https://images.unsplash.com/photo-1549888834-5b7a5f962f8f",
        "latitude": 28.2448,
        "longitude": 83.9685,
        "is_featured": True,
    },
    {
        "name": "Chitwan National Park Safari",
        "city": "Chitwan",
        "region": "Bagmati Province",
        "category": "adventure",
        "description": "Nepal’s premier wildlife reserve known for one-horned rhinos, Bengal tigers, and jungle safaris.",
        "highlights": "Jeep safari\nCanoeing on Rapti River\nTharu cultural shows",
        "best_time_to_visit": "October to March",
        "travel_tips": "Book safaris in advance\nCarry binoculars and insect repellent\nRespect wildlife distance",
        "image_url": "https://images.unsplash.com/photo-1489515217757-5fd1be406fef",
        "latitude": 27.5340,
        "longitude": 84.5050,
        "is_featured": True,
    },
    {
        "name": "Everest Base Camp Trek",
        "city": "Khumbu",
        "region": "Province 1",
        "category": "adventure",
        "description": "Legendary trekking route through the Khumbu Valley leading to the base of Mount Everest.",
        "highlights": "Namche Bazaar acclimatization\nTengboche Monastery\nKala Patthar sunrise",
        "best_time_to_visit": "March-May, October-November",
        "travel_tips": "Train for altitude\nArrange TIMS/Sagarmatha permits\nHire licensed guides for safety",
        "image_url": "https://images.unsplash.com/photo-1549880338-65ddcdfd017b",
        "latitude": 28.0026,
        "longitude": 86.8528,
        "is_featured": False,
    },
    {
        "name": "Bhaktapur Durbar Square",
        "city": "Bhaktapur",
        "region": "Bagmati Province",
        "category": "cultural",
        "description": "Living museum of Newari architecture with palaces, temples, and traditional pottery square.",
        "highlights": "55 Window Palace\nNyatapola Temple\nJuju dhau (curd) tasting",
        "best_time_to_visit": "Year-round",
        "travel_tips": "Entry ticket required\nExplore side alleys for artisans",
        "image_url": "https://images.unsplash.com/photo-1554215194-accb8a88a702",
        "latitude": 27.6710,
        "longitude": 85.4298,
        "is_featured": True,
    },
]


class Command(BaseCommand):
    help = "Seed iconic attractions and experiences across Nepal"

    def handle(self, *args, **options):
        created = 0
        for data in ATTRACTIONS:
            _, was_created = Attraction.objects.update_or_create(
                name=data["name"],
                defaults=data,
            )
            if was_created:
                created += 1
        total = Attraction.objects.count()
        self.stdout.write(
            self.style.SUCCESS(f"Seeded attractions. Created {created} new records. Total attractions: {total}")
        )


