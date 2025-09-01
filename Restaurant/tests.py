# type: ignore

from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status

from Restaurant.models import BookingTable, MenuItem


class MenuItemModelTest(TestCase):
    def test_str_method(self):
        item = MenuItem.objects.create(title="IceCream", price=80, inventory=100)
        self.assertEqual(str(item), "IceCream : 80")

    def test_fields(self):
        item = MenuItem.objects.create(title="Cake", price=120.50, inventory=50)
        self.assertEqual(item.title, "Cake")
        self.assertEqual(float(item.price), 120.50)
        self.assertEqual(item.inventory, 50)


class BookingTableModelTest(TestCase):
    def test_booking_creation(self):
        booking = BookingTable.objects.create(
            name="John Doe", no_of_guests=4, booking_date="2025-09-01"
        )
        self.assertEqual(booking.name, "John Doe")
        self.assertEqual(booking.no_of_guests, 4)
        self.assertEqual(str(booking.booking_date), "2025-09-01")


class UserAuthTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.username = "testuser"
        cls.password = "testpassword"
        cls.user = User.objects.create_user(
            username=cls.username, password=cls.password
        )

    def setUp(self):
        self.client = APIClient()

    def test_login(self):
        response = self.client.post(
            "/auth/token/login/",
            {"username": self.username, "password": self.password},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("auth_token", response.data)
        self.token = response.data["auth_token"]

    def test_logout(self):
        # Login first
        response = self.client.post(
            "/auth/token/login/",
            {"username": self.username, "password": self.password},
            format="json",
        )
        token = response.data["auth_token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")  # type: ignore

        # Logout
        response = self.client.post("/auth/token/logout/", format="json")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class MenuItemTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a user
        cls.username = "testuser"
        cls.password = "testpass123"
        cls.user = User.objects.create_user(
            username=cls.username, password=cls.password
        )

        # Create a menu item
        cls.menu_item = MenuItem.objects.create(title="Pizza", price=9.99, inventory=10)

    def setUp(self):
        # Create client
        self.client = APIClient()

        # Obtain token via API
        response = self.client.post(
            "/auth/token/login/", {"username": self.username, "password": self.password}
        )
        self.assertEqual(response.status_code, 200)  # type: ignore
        self.token = response.data["auth_token"]  # type: ignore

        # Set token in header
        self.client.credentials(HTTP_AUTHORIZATION="Token " + self.token)

    def test_list_menu_items(self):
        response = self.client.get("/restaurant/menu/item/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.json()), 1)

    def test_create_menu_item(self):
        data = {"title": "Pasta", "price": 12.50, "inventory": 5}
        response = self.client.post("/restaurant/menu/item/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.json()["title"], "Pasta")

    def test_update_menu_item(self):
        data = {"title": "Updated Pizza", "price": 10.00, "inventory": 8}
        response = self.client.put(f"/restaurant/menu/item/{self.menu_item.id}/", data)  # type: ignore
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()["title"], "Updated Pizza")

    def test_delete_menu_item(self):
        response = self.client.delete(f"/restaurant/menu/item/{self.menu_item.id}/")  # type: ignore
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class BookingTableTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Create a user
        cls.username = "bookinguser"
        cls.password = "bookingpass123"
        cls.user = User.objects.create_user(
            username=cls.username, password=cls.password
        )

        # Create a booking
        cls.booking = BookingTable.objects.create(
            name="John Doe", no_of_guests=4, booking_date="2025-09-01"
        )

    def setUp(self):
        # Create client
        self.client = APIClient()

        # Obtain token via API
        response = self.client.post(
            "/auth/token/login/",
            {"username": self.username, "password": self.password},
        )
        self.assertEqual(response.status_code, 200)
        self.token = response.data["auth_token"]

        # Set token in header
        self.client.credentials(HTTP_AUTHORIZATION="Token " + self.token)

    def test_list_bookings(self):
        response = self.client.get("/restaurant/menu/booking/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Make sure the booking we created exists
        self.assertGreaterEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "John Doe")

    def test_create_booking(self):
        data = {"name": "Jane Smith", "no_of_guests": 2, "booking_date": "2025-09-05"}
        response = self.client.post("/restaurant/menu/booking/", data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Jane Smith")

    def test_update_booking(self):
        data = {"name": "John Updated", "no_of_guests": 5, "booking_date": "2025-09-01"}
        response = self.client.put(f"/restaurant/menu/booking/{self.booking.id}/", data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "John Updated")

    def test_delete_booking(self):
        response = self.client.delete(f"/restaurant/menu/booking/{self.booking.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
