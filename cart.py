cart = []


def add_to_cart(item, price):
    cart.append((item, price))
    return sum(p for _, p in cart)
