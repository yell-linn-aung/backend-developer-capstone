Little Lemon Restaurant API Routes
==================================

Authentication:
---------------
POST /auth/users/              - Register a new user
# Body example:
# {
#     "username": "newuser",
#     "password": "newpass123"
# }

POST /auth/token/login/        - Login and obtain token
# Body example:
# {
#     "username": "newuser",
#     "password": "newpass123"
# }

POST /auth/token/logout/       - Logout user (delete token)
# Note: Include Authorization header with token

MenuItem Endpoints:
------------------
GET    /restaurant/menu/item/           - List all menu items
POST   /restaurant/menu/item/           - Create a new menu item
GET    /restaurant/menu/item/<id>/      - Retrieve a single menu item
PUT    /restaurant/menu/item/<id>/      - Update a menu item
DELETE /restaurant/menu/item/<id>/      - Delete a menu item
# Example POST/PUT body:
# {
#     "title": "Pasta",
#     "price": 12.50,
#     "inventory": 5
# }

BookingTable Endpoints:
----------------------
GET    /restaurant/menu/booking/        - List all bookings
POST   /restaurant/menu/booking/        - Create a new booking
GET    /restaurant/menu/booking/<id>/   - Retrieve a single booking
PUT    /restaurant/menu/booking/<id>/   - Update a booking
DELETE /restaurant/menu/booking/<id>/   - Delete a booking
# Example POST/PUT body:
# {
#     "name": "Jane Smith",
#     "no_of_guests": 2,
#     "booking_date": "2025-09-05"
# }
