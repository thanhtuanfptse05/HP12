from decimal import Decimal

from django.conf import settings

from .models import Product


class Cart:
    """Lớp quản lý giỏ hàng lưu trữ trong Django Session."""

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart
        self._cached_items = None

    def add(self, product, quantity=1, update_quantity=False):
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.price),
            }
        if update_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        self._cached_items = None
        self.save()

    def remove(self, product):
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self._cached_items = None
            self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        if self._cached_items is None:
            product_ids = self.cart.keys()
            products = Product.objects.filter(id__in=product_ids)
            product_map = {str(product.id): product for product in products}
            items = []
            for product_id, raw_item in self.cart.items():
                product = product_map.get(product_id)
                if product is None:
                    continue
                price = Decimal(raw_item['price'])
                quantity = raw_item['quantity']
                items.append(
                    {
                        'product': product,
                        'quantity': quantity,
                        'price': price,
                        'total_price': price * quantity,
                    }
                )
            self._cached_items = items
        return iter(self._cached_items)

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(
            Decimal(item['price']) * item['quantity']
            for item in self.cart.values()
        )

    def clear(self):
        self.cart.clear()
        self.cart = {}
        if settings.CART_SESSION_ID in self.session:
            del self.session[settings.CART_SESSION_ID]
        self._cached_items = None
        self.save()
