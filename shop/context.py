def cart_count(request):
    # shows the number of items in the cart on every page
    cart = request.session.get("cart", {})
    return {"cart_count": sum(cart.values())}
