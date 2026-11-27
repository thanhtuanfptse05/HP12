from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.contrib import admin
from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse

from .admin import CategoryAdmin, OrderAdmin, OrderItemInline, ProductAdmin
from .models import Category, Order, OrderItem, Product


class Lesson11FullRegressionAndProductionTests(TestCase):
    """Kiểm thử hồi quy đầy đủ toàn khóa (Bài 1–11) và cấu hình triển khai (Bài 11)."""

    def setUp(self):
        self.cat_robot = Category.objects.create(name='Robot và lắp ráp', slug='robot-va-lap-rap')
        self.cat_sci = Category.objects.create(name='Khám phá khoa học', slug='kham-pha-khoa-hoc')
        self.p1 = Product.objects.create(
            category=self.cat_robot,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            price=Decimal('249000.00'),
            stock=10,
            available=True,
        )
        self.p2 = Product.objects.create(
            category=self.cat_sci,
            name='Bộ thí nghiệm nuôi tinh thể',
            slug='bo-thi-nghiem-nuoi-tinh-the',
            price=Decimal('179000.00'),
            stock=8,
            available=True,
        )
        self.p_hidden = Product.objects.create(
            category=self.cat_robot,
            name='Sản phẩm ẩn',
            slug='san-pham-an',
            price=Decimal('99000.00'),
            stock=0,
            available=False,
        )

    def test_catalog_filter_detail_404_and_no_image_fallback(self):
        home = self.client.get(reverse('store:product_list'))
        self.assertEqual(home.status_code, 200)
        self.assertContains(home, 'static/images/no_image.png')
        self.assertNotContains(home, 'Sản phẩm ẩn')

        cat_res = self.client.get(self.cat_robot.get_absolute_url())
        self.assertContains(cat_res, 'Robot lắp ráp MiniBot')
        self.assertNotContains(cat_res, 'Bộ thí nghiệm nuôi tinh thể')

        self.assertEqual(self.client.get(self.p1.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get(self.p_hidden.get_absolute_url()).status_code, 404)
        self.assertEqual(self.client.get('/99999/khong-ton-tai/').status_code, 404)

    def test_end_to_end_shopping_auth_checkout_and_admin_verification(self):
        # 1. Đăng ký & kiểm tra Navbar động
        reg_res = self.client.post(
            reverse('store:register'),
            {
                'username': 'tuan_hobbybox',
                'password1': 'HobbyBox2026!',
                'password2': 'HobbyBox2026!',
            },
            follow=True,
        )
        self.assertTrue(reg_res.context['user'].is_authenticated)
        self.assertContains(reg_res, 'Chào, tuan_hobbybox')

        # 2. Thêm 2 sản phẩm, cập nhật số lượng, xóa bớt 1 sản phẩm
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2})
        self.client.post(reverse('store:cart_add', args=[self.p2.id]), {'quantity': 1})
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 1, 'update': True})
        self.client.get(reverse('store:cart_remove', args=[self.p2.id]))
        self.assertContains(self.client.get(reverse('store:cart_detail')), '249.000 VNĐ')

        # 3. Đặt hàng & kiểm tra giỏ hàng về 0
        order_res = self.client.post(
            reverse('store:order_create'),
            {
                'first_name': 'Tuấn',
                'last_name': 'Nguyễn',
                'email': 'tuan@example.com',
                'address': 'Số 5 Duy Tân',
                'postal_code': '100000',
                'city': 'Hà Nội',
            },
        )
        self.assertEqual(order_res.status_code, 200)
        self.assertContains(order_res, 'Cảm ơn bạn đã đặt hàng')
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(OrderItem.objects.count(), 1)
        self.assertEqual(self.client.session.get(settings.CART_SESSION_ID, {}), {})

        order = Order.objects.get()

        # 4. Đăng xuất khách -> đăng nhập Admin kiểm tra Category, Product, Order Inline & cập nhật Paid
        self.client.get(reverse('store:logout'))
        User.objects.create_superuser('admin_b11', 'admin@example.com', 'AdminPass123!')
        self.assertTrue(self.client.login(username='admin_b11', password='AdminPass123!'))
        self.assertEqual(self.client.get('/admin/store/category/').status_code, 200)
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)
        self.assertContains(
            self.client.get(f'/admin/store/order/{order.id}/change/'),
            'Robot lắp ráp MiniBot',
        )
        self.client.post(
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
        )
        order.refresh_from_db()
        self.assertTrue(order.paid)

        # 5. Khách đăng nhập lại xem lịch sử đơn hàng thấy Đã xác nhận thanh toán
        self.client.login(username='tuan_hobbybox', password='HobbyBox2026!')
        hist_res = self.client.get(reverse('store:order_history'))
        self.assertContains(hist_res, 'Đã xác nhận thanh toán')

    def test_production_settings_whitenoise_and_collectstatic_artifacts(self):
        self.assertIn('whitenoise.middleware.WhiteNoiseMiddleware', settings.MIDDLEWARE)
        self.assertTrue(str(settings.STATIC_ROOT).endswith('staticfiles'))
        static_root = Path(settings.STATIC_ROOT)
        self.assertTrue((static_root / 'css' / 'custom.css').is_file())
        self.assertIsInstance(admin.site._registry[Category], CategoryAdmin)
        self.assertIsInstance(admin.site._registry[Product], ProductAdmin)
        self.assertIsInstance(admin.site._registry[Order], OrderAdmin)
        self.assertIn(OrderItemInline, admin.site._registry[Order].inlines)

    @override_settings(DEBUG=False, ALLOWED_HOSTS=['testserver', '127.0.0.1'])
    def test_debug_false_hides_traceback_and_returns_clean_404(self):
        res = self.client.get('/khong-ton-tai-url/')
        self.assertEqual(res.status_code, 404)
        self.assertNotContains(res, 'URLconf defined in', status_code=404)
