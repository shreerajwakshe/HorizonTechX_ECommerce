# HorizonTechX_ECommerce
E-Commerce web app built with Django: product listing, cart, login, orders and order tracking. Horizon TechX Full Stack internship.
# HorizonTechX_ECommerce

E-Commerce Web Application - Full Stack Development Internship (Horizon TechX), Task 1

A simple online store where users can browse products, add them to a cart, register / login, place orders and track them.

## Tech Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Django (Python)
- **Database:** SQLite (users, products, orders)

## Features

- Product listing with search, and a product details page
- Shopping cart (stored in the session) with add / remove
- User registration, login and logout
- Checkout with delivery details and validation
- Order placement (stock reduces automatically)
- Order tracking: Placed → Packed → Shipped → Delivered
- Admin panel to add products and update order status

## JavaScript used

- Live product search while typing
- Confirmation box before removing a cart item
- Phone number field accepts only digits

## How to run

1. Install Python 3 and open a terminal in this folder.

2. Install Django:
   ```
   python -m pip install -r requirements.txt
   ```

3. Create the database:
   ```
   python manage.py migrate
   ```

4. Add sample products:
   ```
   python manage.py load_products
   ```

5. (Optional) Create an admin account:
   ```
   python manage.py createsuperuser
   ```

6. Start the server:
   ```
   python manage.py runserver
   ```

7. Open **http://127.0.0.1:8000/** in the browser.

## How to use

1. Click **Register** and create an account.
2. Open a product, choose the quantity and click **Add to Cart**.
3. Go to the cart and click **Proceed to Checkout**, fill in the details and place the order.
4. Click **My Orders → Track order** to see the order status.
5. To change the status: open **http://127.0.0.1:8000/admin/**, login with the admin account, go to **Orders** and change the status. Refresh the order page to see the tracker update.

## Project structure

```
HorizonTechX_ECommerce/
├── manage.py
├── ecommerce/        project settings and main urls
├── shop/             the main app
│   ├── models.py     Product, Order, OrderItem
│   ├── views.py      home, cart, checkout, orders, register
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
├── templates/        HTML pages
└── static/           style.css and script.js
```

## Run the tests

```
python manage.py test
```
