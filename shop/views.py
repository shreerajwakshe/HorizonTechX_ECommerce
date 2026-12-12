from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem


# ---------- Products ----------

def home(request):
    query = request.GET.get("q", "")
    products = Product.objects.all()
    if query:
        products = products.filter(name__icontains=query)
    return render(request, "shop/home.html", {"products": products, "query": query})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, "shop/product_detail.html", {"product": product})


# ---------- Cart (stored in the session) ----------

def get_cart_items(request):
    cart = request.session.get("cart", {})
    items = []
    total = 0
    for product_id, quantity in cart.items():
        product = Product.objects.filter(id=product_id).first()
        if product is None:
            continue
        subtotal = product.price * quantity
        total = total + subtotal
        items.append({"product": product, "quantity": quantity, "subtotal": subtotal})
    return items, total


def cart(request):
    items, total = get_cart_items(request)
    return render(request, "shop/cart.html", {"items": items, "total": total})


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    quantity = request.POST.get("quantity", "1")
    if not quantity.isdigit() or int(quantity) < 1:
        quantity = 1
    quantity = int(quantity)

    cart = request.session.get("cart", {})
    key = str(product_id)
    new_quantity = cart.get(key, 0) + quantity

    if new_quantity > product.stock:
        messages.error(request, "Only " + str(product.stock) + " pieces of " + product.name + " in stock")
    else:
        cart[key] = new_quantity
        request.session["cart"] = cart
        messages.success(request, product.name + " added to cart")

    return redirect("cart")


@require_POST
def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    cart.pop(str(product_id), None)
    request.session["cart"] = cart
    messages.success(request, "Item removed from cart")
    return redirect("cart")


# ---------- Orders ----------

@login_required
def checkout(request):
    items, total = get_cart_items(request)

    if len(items) == 0:
        messages.error(request, "Your cart is empty")
        return redirect("cart")

    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        address = request.POST.get("address", "").strip()
        phone = request.POST.get("phone", "").strip()

        # validation
        error = ""
        if full_name == "" or address == "":
            error = "Please fill all the fields"
        elif not phone.isdigit() or len(phone) != 10:
            error = "Phone number must be 10 digits"
        else:
            for item in items:
                if item["quantity"] > item["product"].stock:
                    error = item["product"].name + " is out of stock"

        if error != "":
            messages.error(request, error)
        else:
            order = Order.objects.create(
                user=request.user,
                full_name=full_name,
                address=address,
                phone=phone,
                total=total,
            )
            for item in items:
                product = item["product"]
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item["quantity"],
                    price=product.price,
                )
                product.stock = product.stock - item["quantity"]
                product.save()

            request.session["cart"] = {}
            messages.success(request, "Order placed successfully!")
            return redirect("order_detail", order_id=order.id)

    return render(request, "shop/checkout.html", {"items": items, "total": total})


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "shop/my_orders.html", {"orders": orders})


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # build the tracking steps
    all_steps = ["Placed", "Packed", "Shipped", "Delivered"]
    current = all_steps.index(order.status)
    steps = []
    for i in range(len(all_steps)):
        steps.append({"name": all_steps[i], "done": i <= current})

    return render(request, "shop/order_detail.html", {"order": order, "steps": steps})


# ---------- Register ----------

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Welcome, " + user.username + "! Your account is created.")
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "shop/register.html", {"form": form})
