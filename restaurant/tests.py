from django.test import TestCase
from .models import MenuItem

class MenuItemTest(TestCase):
    def test_create_item(self):
        item = MenuItem.objects.create(title="Burger", price=5.99, inventory=10)
        self.assertEqual(item.title, "Burger")
        self.assertEqual(item.price, 5.99)