from django.test import TestCase
from restaurant.models import Booking
from datetime import datetime


class BookingModelTest(TestCase):

    def test_booking_creation(self):
        booking = Booking.objects.create(
            name="John Doe",
            guests=4,
            booking_date=datetime(2026, 1, 1, 10, 0)
        )

        self.assertEqual(booking.name, "John Doe")
        self.assertEqual(booking.guests, 4)