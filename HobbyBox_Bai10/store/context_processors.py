from .cart import Cart


def cart(request):
    """Đưa biến cart vào context của mọi template."""
    return {'cart': Cart(request)}
