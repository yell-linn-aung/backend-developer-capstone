from django.urls import path
from .views import BookingListView, MenuItemsView, SingleBookingView, SingleMenuItemView

urlpatterns = [
    # MenuItem endpoints
    path("item/", MenuItemsView.as_view()),
    path("item/<int:pk>/", SingleMenuItemView.as_view()),
    # BookingTable endpoints
    path("booking/", BookingListView.as_view()),
    path("booking/<int:pk>/", SingleBookingView.as_view()),
]
