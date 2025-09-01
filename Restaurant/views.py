from rest_framework import generics
from rest_framework import permissions
from .models import BookingTable, MenuItem
from .serializers import BookingTableSerializer, MenuItemSerializer


# Create your views here.
class MenuItemsView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer


class BookingListView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    queryset = BookingTable.objects.all()
    serializer_class = BookingTableSerializer


class SingleBookingView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    queryset = BookingTable.objects.all()
    serializer_class = BookingTableSerializer
