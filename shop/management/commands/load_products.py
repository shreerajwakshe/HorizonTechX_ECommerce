from django.core.management.base import BaseCommand
from shop.models import Product


class Command(BaseCommand):
    help = "Adds some sample products to the store"

    def handle(self, *args, **kwargs):
        products = [
            ("Running Shoes", "Light and comfortable shoes for daily running.", 1999, "👟", 15),
            ("Backpack", "Water resistant backpack with a laptop compartment.", 1299, "🎒", 20),
            ("Wireless Earbuds", "Bluetooth earbuds with 20 hours of battery life.", 2499, "🎧", 12),
            ("Smart Watch", "Track steps, heart rate and notifications.", 3499, "⌚", 8),
            ("Water Bottle", "1 litre steel bottle that keeps water cold for 12 hours.", 499, "🍶", 30),
            ("Sunglasses", "UV protected sunglasses with a stylish frame.", 899, "🕶️", 25),
            ("Notebook Set", "Pack of 3 ruled notebooks for college.", 249, "📓", 50),
            ("Desk Lamp", "LED desk lamp with adjustable brightness.", 799, "💡", 10),
        ]

        for name, description, price, icon, stock in products:
            Product.objects.get_or_create(
                name=name,
                defaults={"description": description, "price": price, "icon": icon, "stock": stock},
            )

        self.stdout.write("Sample products added!")
