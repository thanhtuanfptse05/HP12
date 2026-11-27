from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.contrib import admin
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .admin import CategoryAdmin, ProductAdmin
from .models import Category, Product


class Lesson04HomepageAndRegressionTests(TestCase):
    """Kiểm tra trang chủ động ORM, static/media, Admin Bài 3 và bảo mật ORM."""

    def setUp(self):
        self.cat_robot = Category.objects.create(name='Robot và lắp ráp', slug='robot-va-lap-rap')
        self.cat_science = Category.objects.create(name='Khám phá khoa học', slug='kham-pha-khoa-hoc')
        self.cat_craft = Category.objects.create(name='Thủ công sáng tạo', slug='thu-cong-sang-tao')

        self.prod_with_img = Product.objects.create(
            category=self.cat_robot,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            image='products/2026/11/26/product-minibot.jpg',
            price=Decimal('249000.00'),
            stock=20,
            available=True,
        )
        self.prod_no_img = Product.objects.create(
            category=self.cat_science,
            name='Bộ thí nghiệm mạch điện cơ bản',
            slug='bo-thi-nghiem-mach-dien-co-ban',
            image='',
            price=Decimal('145000.00'),
            stock=8,
            available=True,
        )
        self.prod_hidden = Product.objects.create(
            category=self.cat_craft,
            name='Sản phẩm tạm ngưng bán',
            slug='san-pham-tam-ngung-ban',
            price=Decimal('99000.00'),
            stock=0,
            available=False,
        )

    def test_homepage_returns_200_and_renders_categories_and_available_products(self):
        response = self.client.get(reverse('store:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'store/base.html')
        self.assertTemplateUsed(response, 'store/product/list.html')

        html = response.content.decode('utf-8')
        self.assertIn('Robot và lắp ráp', html)
        self.assertIn('Khám phá khoa học', html)
        self.assertIn('Thủ công sáng tạo', html)
        self.assertIn('Robot lắp ráp MiniBot', html)
        self.assertIn('249.000 VNĐ', html)
        self.assertIn('Bộ thí nghiệm mạch điện cơ bản', html)
        self.assertIn('static/images/no_image.png', html)
        self.assertNotIn('Sản phẩm tạm ngưng bán', html)
        self.assertNotIn('$', html)

    def test_homepage_empty_state(self):
        Product.objects.all().delete()
        response = self.client.get(reverse('store:product_list'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('Chưa có sản phẩm nào đang mở bán', response.content.decode('utf-8'))

    def test_orm_queries_are_safe_against_sql_injection(self):
        malicious_input = "' OR '1'='1"
        matched = Product.objects.filter(available=True, name=malicious_input)
        self.assertEqual(matched.count(), 0)
        self.assertEqual(Product.objects.count(), 3)

    def test_auth_pages_and_static_images_work(self):
        self.assertEqual(self.client.get(reverse('store:login')).status_code, 200)
        self.assertEqual(self.client.get(reverse('store:register')).status_code, 200)
        static_img = Path(settings.BASE_DIR) / 'static' / 'images'
        self.assertTrue((static_img / 'no_image.png').is_file())
        self.assertTrue((static_img / 'banner-hobbybox.png').is_file())

    def test_admin_login_and_product_management_still_work(self):
        self.assertIsInstance(admin.site._registry[Category], CategoryAdmin)
        self.assertIsInstance(admin.site._registry[Product], ProductAdmin)
        User.objects.create_superuser('admin_b4', 'admin@example.com', 'AdminPass123!')
        self.client.login(username='admin_b4', password='AdminPass123!')
        res = self.client.get('/admin/store/product/')
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Robot lắp ráp MiniBot')
