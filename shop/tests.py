from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Product, Order


class ShopTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(name="Shoes", description="Nice shoes", price=1000, icon="👟", stock=5)
        self.user = User.objects.create_user(username="ravi", password="test12345")

    def test_home_and_search(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Shoes")
        response = self.client.get(reverse("home"), {"q": "laptop"})
        self.assertNotContains(response, "Shoes")

    def test_product_detail(self):
        response = self.client.get(reverse("product_detail", args=[self.product.id]))
        self.assertContains(response, "Nice shoes")

    def test_register_and_login(self):
        response = self.client.post(reverse("register"), {
            "username": "newuser", "password1": "StrongPass#2026", "password2": "StrongPass#2026",
        })
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.client.logout()
        self.assertTrue(self.client.login(username="ravi", password="test12345"))

    def test_cart_add_and_remove(self):
        self.client.post(reverse("add_to_cart", args=[self.product.id]), {"quantity": 2})
        response = self.client.get(reverse("cart"))
        self.assertContains(response, "₹2000")
        self.client.post(reverse("remove_from_cart", args=[self.product.id]))
        response = self.client.get(reverse("cart"))
        self.assertContains(response, "Your cart is empty")

    def test_cannot_add_more_than_stock(self):
        self.client.post(reverse("add_to_cart", args=[self.product.id]), {"quantity": 9})
        response = self.client.get(reverse("cart"))
        self.assertContains(response, "Your cart is empty")

    def test_checkout_requires_login(self):
        response = self.client.get(reverse("checkout"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_place_order_and_tracking(self):
        self.client.login(username="ravi", password="test12345")
        self.client.post(reverse("add_to_cart", args=[self.product.id]), {"quantity": 2})
        response = self.client.post(reverse("checkout"), {
            "full_name": "Ravi Kumar", "address": "Mumbai", "phone": "9876543210",
        })
        order = Order.objects.get()
        self.assertRedirects(response, reverse("order_detail", args=[order.id]))
        self.assertEqual(order.total, 2000)
        self.assertEqual(order.status, "Placed")
        self.assertEqual(order.items.count(), 1)

        # stock should reduce and cart should be empty
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 3)
        self.assertContains(self.client.get(reverse("cart")), "Your cart is empty")

        # admin changes the status, user sees it in the tracker
        order.status = "Shipped"
        order.save()
        response = self.client.get(reverse("order_detail", args=[order.id]))
        self.assertContains(response, "Shipped")
        self.assertEqual([s["done"] for s in response.context["steps"]], [True, True, True, False])

    def test_invalid_phone_is_rejected(self):
        self.client.login(username="ravi", password="test12345")
        self.client.post(reverse("add_to_cart", args=[self.product.id]))
        self.client.post(reverse("checkout"), {"full_name": "Ravi", "address": "Mumbai", "phone": "123"})
        self.assertEqual(Order.objects.count(), 0)

    def test_user_cannot_see_other_users_order(self):
        other = User.objects.create_user(username="other", password="test12345")
        order = Order.objects.create(user=other, full_name="X", address="Y", phone="9876543210", total=10)
        self.client.login(username="ravi", password="test12345")
        response = self.client.get(reverse("order_detail", args=[order.id]))
        self.assertEqual(response.status_code, 404)
