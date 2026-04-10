from rest_framework import serializers
from .models import MenuItem, Booking


# -------------------------
# MENU SERIALIZER
# -------------------------
class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = '__all__'


# -------------------------
# BOOKING SERIALIZER
# -------------------------
class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'