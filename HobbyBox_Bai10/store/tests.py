from decimal import Decimal

from django.conf import settings
from django.contrib import admin
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .admin import OrderAdmin, OrderItemInline
from .models import Category, Order, OrderItem, Product


class Lesson10OrderAdminAndRegressionTests(TestCase):
    """Kiểm thử đặt hàng POST, lịch sử đơn hàng, Admin Orders + Inline (Bài 10) và hồi quy Bài 1–9."""

    def setUp(self):
        self.cat = Category.objects.create(name='Robot và lắp ráp', slug='robot-va-lap-rap')
        self.p1 = Product.objects.create(
            category=self.cat,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            price=Decimal('249000.00'),
            stock=10,
            available=True,
        )
        self.p2 = Product.objects.create(
            category=self.cat,
            name='Xe năng lượng mặt trời',
            slug='xe-nang-luong-mat-troi',
            price=Decimal('199000.00'),
            stock=5,
            available=True,
        )

    def test_catalog_cart_and_auth_regression(self):
        self.assertEqual(self.client.get(reverse('store:product_list')).status_code, 200)
        self.assertEqual(self.client.get(self.cat.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get(self.p1.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get('/99999/khong-ton-tai/').status_code, 404)

        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2})
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 3, 'update': True})
        cart_res = self.client.get(reverse('store:cart_detail'))
        self.assertContains(cart_res, '747.000 VNĐ')
        self.client.get(reverse('store:cart_remove', args=[self.p1.id]))
        self.assertContains(self.client.get(reverse('store:cart_detail')), 'Giỏ hàng của bạn đang trống')

    def test_post_order_create_saves_order_items_clears_cart_and_renders_created(self):
        user = User.objects.create_user(
            username='minh_stem',
            password='StemPassword2026!',
            first_name='Minh',
            last_name='Phạm',
            email='minh@example.com',
        )
        self.client.force_login(user)
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2})
        self.client.post(reverse('store:cart_add', args=[self.p2.id]), {'quantity': 1})

        res = self.client.post(
            reverse('store:order_create'),
            {
                'first_name': 'Minh',
                'last_name': 'Phạm',
                'email': 'minh@example.com',
                'address': 'Số 18 Hoàng Quốc Việt',
                'postal_code': '100000',
                'city': 'Hà Nội',
            },
        )
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Cảm ơn bạn đã đặt hàng')

        order = Order.objects.get()
        self.assertEqual(order.user, user)
        self.assertEqual(order.items.count(), 2)
        self.assertEqual(order.get_total_cost(), Decimal('697000.00'))
        self.assertContains(res, f'#{order.id}')
        self.assertContains(res, '697.000 VNĐ')
        self.assertEqual(self.client.session.get(settings.CART_SESSION_ID, {}), {})
        self.assertContains(res, '<span class="hb-cart-badge">0</span>')

        hist_res = self.client.get(reverse('store:order_history'))
        self.assertEqual(hist_res.status_code, 200)
        self.assertContains(hist_res, f'Đơn hàng #{order.id}')
        self.assertContains(hist_res, 'Đang xử lý / Chờ giao hàng')

    def test_guest_checkout_saves_order_with_null_user_and_history_requires_login(self):
        anon_hist = self.client.get(reverse('store:order_history'))
        self.assertEqual(anon_hist.status_code, 302)
        self.assertIn(reverse('store:login'), anon_hist.url)

        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 1})
        res = self.client.post(
            reverse('store:order_create'),
            {
                'first_name': 'An',
                'last_name': 'Lê',
                'email': 'an@example.com',
                'address': 'Quận 3',
                'postal_code': '700000',
                'city': 'TP. Hồ Chí Minh',
            },
        )
        self.assertEqual(res.status_code, 200)
        self.assertIsNone(Order.objects.get().user)

    def test_invalid_order_form_keeps_cart_and_shows_errors(self):
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 1})
        res = self.client.post(
            reverse('store:order_create'),
            {
                'first_name': '',
                'last_name': 'Lê',
                'email': 'khong-hop-le',
                'address': '',
                'postal_code': '',
                'city': '',
            },
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(self.client.session[settings.CART_SESSION_ID][str(self.p1.id)]['quantity'], 1)
        self.assertContains(res, 'alert-danger')

    def test_admin_login_checks_order_inline_and_updates_paid_status(self):
        customer = User.objects.create_user(
            username='khach_hang',
            password='StemPassword2026!',
            first_name='Lan',
            last_name='Trần',
            email='lan@example.com',
        )
        order = Order.objects.create(
            user=customer,
            first_name='Lan',
            last_name='Trần',
            email='lan@example.com',
            address='Số 12 Xuân Thủy',
            postal_code='100000',
            city='Hà Nội',
        )
        OrderItem.objects.create(order=order, product=self.p1, price=self.p1.price, quantity=2)
        OrderItem.objects.create(order=order, product=self.p2, price=self.p2.price, quantity=1)

        self.assertIsInstance(admin.site._registry[Order], OrderAdmin)
        self.assertIn(OrderItemInline, admin.site._registry[Order].inlines)

        # Đăng nhập trang quản trị Django Admin
        User.objects.create_superuser('admin_b10', 'admin@example.com', 'AdminPass123!')
        logged_in = self.client.login(username='admin_b10', password='AdminPass123!')
        self.assertTrue(logged_in)

        # Kiểm tra trang danh sách Sản phẩm & Đơn hàng trong Admin
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)
        order_list_res = self.client.get('/admin/store/order/')
        self.assertEqual(order_list_res.status_code, 200)
        self.assertContains(order_list_res, 'lan@example.com')

        # Mở trang chi tiết Order trong Admin để kiểm tra OrderItemInline
        order_detail_res = self.client.get(f'/admin/store/order/{order.id}/change/')
        self.assertEqual(order_detail_res.status_code, 200)
        self.assertContains(order_detail_res, 'Robot lắp ráp MiniBot')
        self.assertContains(order_detail_res, 'Xe năng lượng mặt trời')

        # Cập nhật Paid=True trực tiếp qua list_editable trong Admin
        update_res = self.client.post(
            '/admin/store/order/',
            {
                'form-TOTAL_FORMS': '1',
                'form-INITIAL_FORMS': '1',
                'form-MIN_NUM_FORMS': '0',
                'form-MAX_NUM_FORMS': '1000',
                'form-0-id': str(order.id),
                'form-0-paid': 'on',
                '_save': 'Save',
            },
            follow=True,
        )
        self.assertEqual(update_res.status_code, 200)
        order.refresh_from_db()
        self.assertTrue(order.paid)

        # Khách hàng xem lại /orders/ thấy trạng thái đã đổi sang Đã xác nhận thanh toán
        self.client.force_login(customer)
        hist_res = self.client.get(reverse('store:order_history'))
        self.assertContains(hist_res, 'Đã xác nhận thanh toán')
