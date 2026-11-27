from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Order, OrderItem, Product


class Lesson09CheckoutAndRegressionTests(TestCase):
    """Kiểm thử model Order/OrderItem, ModelForm thanh toán GET (Bài 9) và hồi quy Bài 1–8."""

    def setUp(self):
        self.cat = Category.objects.create(name='Thủ công sáng tạo', slug='thu-cong-sang-tao')
        self.p1 = Product.objects.create(
            category=self.cat,
            name='Bộ lắp ghép gỗ 3D tàu vũ trụ',
            slug='bo-lap-ghep-go-3d-tau-vu-tru',
            price=Decimal('185000.00'),
            stock=10,
            available=True,
        )
        self.p2 = Product.objects.create(
            category=self.cat,
            name='Bộ tô tượng sáng tạo',
            slug='bo-to-tuong-sang-tao',
            price=Decimal('89000.00'),
            stock=15,
            available=True,
        )

    def test_catalog_cart_auth_and_admin_regression(self):
        self.assertEqual(self.client.get(reverse('store:product_list')).status_code, 200)
        self.assertEqual(self.client.get(self.p1.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get('/99999/sai/').status_code, 404)

        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2})
        self.client.post(reverse('store:cart_add', args=[self.p2.id]), {'quantity': 1})
        self.client.get(reverse('store:cart_remove', args=[self.p2.id]))
        cart_res = self.client.get(reverse('store:cart_detail'))
        self.assertContains(cart_res, '370.000 VNĐ')

        User.objects.create_superuser('admin_b9', 'admin@example.com', 'AdminPass123!')
        self.client.login(username='admin_b9', password='AdminPass123!')
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)

    def test_order_and_order_item_models_cost_calculation(self):
        order = Order.objects.create(
            first_name='Minh',
            last_name='Nguyễn',
            email='minh@example.com',
            address='Số 10 Xuân Thủy',
            postal_code='100000',
            city='Hà Nội',
        )
        OrderItem.objects.create(order=order, product=self.p1, price=self.p1.price, quantity=2)
        self.assertEqual(str(order), f'Order {order.id}')
        self.assertEqual(order.get_total_cost(), Decimal('370000.00'))

    def test_order_create_redirects_when_cart_empty(self):
        res = self.client.get(reverse('store:order_create'), follow=True)
        self.assertRedirects(res, reverse('store:product_list'))

    def test_order_create_renders_summary_and_prefills_authenticated_user(self):
        user = User.objects.create_user(
            username='lan_stem',
            password='StemPassword2026!',
            first_name='Lan',
            last_name='Trần',
            email='lan@example.com',
        )
        self.client.force_login(user)
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2})

        res = self.client.get(reverse('store:order_create'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Thông tin giao hàng')
        self.assertContains(res, 'Bộ lắp ghép gỗ 3D tàu vũ trụ')
        self.assertContains(res, '370.000 VNĐ')
        self.assertContains(res, 'value="Lan"')
        self.assertContains(res, 'value="Trần"')
        self.assertContains(res, 'value="lan@example.com"')

    def test_cart_page_links_to_order_create(self):
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 1})
        res = self.client.get(reverse('store:cart_detail'))
        self.assertContains(res, reverse('store:order_create'))
