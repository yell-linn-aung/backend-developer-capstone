from rest_framework import serializers
from .models import BookingTable, MenuItem


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = "__all__"
        read_only_fields = ["id"]


class BookingTableSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookingTable
        fields = "__all__"
        read_only_fields = ["id"]

    def validate(self, attrs):
        if attrs["no_of_guests"] > 8:
            raise serializers.ValidationError("Can not book more than 8 people")
        return attrs
