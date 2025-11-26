# Project-Level URLs

- GET	/admin/	Django admin panel
- POST	/auth/users/	Create a new user (Djoser)
- POST	/auth/token/login/	Obtain authentication token
- POST	/auth/token/logout/	Logout and invalidate token


# Restaurant App URLs

1. /restaurant/

## Index

- GET	/restaurant/	Simple index view

# Menu Endpoints

- GET	/restaurant/menu/	Retrieve all menu items
- POST	/restaurant/menu/	Create a new menu item
- GET	/restaurant/menu/<pk>	Retrieve a menu item by its ID
- PUT	/restaurant/menu/<pk>	Update an existing menu item
- DELETE	/restaurant/menu/<pk>	Delete a menu item

# Token Authentication (DRF Token Auth)

POST  /restaurant/api-token-auth/

Request body:

{
  "username": "yourusername",
  "password": "yourpassword"
}


Response:

{
  "token": "your_generated_token"
}

# Booking Endpoints (Router-Based)

1. /restaurant/booking/

- GET	/restaurant/booking/	List all bookings
- POST	/restaurant/booking/	Create a new booking
- GET	/restaurant/booking/<pk>/	Retrieve a booking by ID
- PUT	/restaurant/booking/<pk>/	Update a booking
- DELETE	/restaurant/booking/<pk>/	Delete a booking



