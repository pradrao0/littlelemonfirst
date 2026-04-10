from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token


class BookingViewTest(TestCase):

    def setUp(self):
        # create user
        self.user = User.objects.create_user(username="testuser", password="testpass")

        # create token (IMPORTANT FOR DRF AUTH)
        self.token = Token.objects.create(user=self.user)

        self.auth_header = {
            'HTTP_AUTHORIZATION': f'Token {self.token.key}'
        }

    def test_get_bookings(self):
        response = self.client.get('/booking/', **self.auth_header)
        self.assertEqual(response.status_code, 200)

    def test_create_booking(self):
        data = {
            "name": "John Doe",
            "guests": 3,
            "booking_date": "2026-01-01T10:00:00Z"
        }

        response = self.client.post(
            '/booking/',
            data,
            content_type='application/json',
            **self.auth_header
        )

        self.assertEqual(response.status_code, 201)