from rest_framework import generics, permissions
from django.shortcuts import render
from rest_framework.filters import OrderingFilter, SearchFilter

from .models import MenuItem, Booking
from .serializers import MenuItemSerializer, BookingSerializer


# -------------------------
# HOME PAGE
# -------------------------
def index(request):
    return render(request, 'index.html')


# =====================================================
# MENU API
# =====================================================
class MenuItemsView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['title']
    ordering_fields = ['price', 'inventory']


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# =====================================================
# BOOKING API
# =====================================================
class BookingView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [OrderingFilter]

    # FIXED FIELD NAME HERE 👇
    ordering_fields = ['booking_date', 'guests']


class SingleBookingView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    permission_classes = [permissions.IsAuthenticated]