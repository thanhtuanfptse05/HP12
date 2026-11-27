from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class Lesson05DetailAndRegressionTests(TestCase):
    """Kiểm tra URL động, lọc danh mục, trang chi tiết, 404 và hồi quy trang chủ/Admin."""

    def setUp(self):
        self.cat_robot = Category.objects.create(name='Robot và lắp ráp', slug='robot-va-lap-rap')
        self.cat_science = Category.objects.create(name='Khám phá khoa học', slug='kham-pha-khoa-hoc')

        self.p1 = Product.objects.create(
            category=self.cat_robot,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            image='products/2026/11/26/product-minibot.jpg',
            description='Mô tả MiniBot dành cho học sinh.',
            price=Decimal('249000.00'),
            stock=20,
            available=True,
        )
        self.p2 = Product.objects.create(
            category=self.cat_robot,
            name='Xe năng lượng mặt trời',
            slug='xe-nang-luong-mat-troi',
            description='Mô tả Xe năng lượng mặt trời.',
            price=Decimal('199000.00'),
            stock=15,
            available=True,
        )
        self.p3 = Product.objects.create(
            category=self.cat_science,
            name='Bộ thí nghiệm tinh thể',
            slug='bo-thi-nghiem-tinh-the',
            description='Mô tả Bộ thí nghiệm tinh thể.',
            price=Decimal('189000.00'),
            stock=0,
            available=True,
        )
        self.p_hidden = Product.objects.create(
            category=self.cat_robot,
            name='Sản phẩm ẩn',
            slug='san-pham-an',
            price=Decimal('100000.00'),
            stock=5,
            available=False,
        )

    def test_homepage_auth_and_admin_remain_functional(self):
        home = self.client.get(reverse('store:product_list'))
        self.assertEqual(home.status_code, 200)
        self.assertNotContains(home, 'Sản phẩm ẩn')
        self.assertEqual(self.client.get(reverse('store:login')).status_code, 200)
        self.assertEqual(self.client.get(reverse('store:register')).status_code, 200)

        User.objects.create_superuser('admin_b5', 'admin@example.com', 'AdminPass123!')
        self.client.login(username='admin_b5', password='AdminPass123!')
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)

    def test_get_absolute_url_returns_expected_paths(self):
        self.assertEqual(self.cat_robot.get_absolute_url(), '/robot-va-lap-rap/')
        self.assertEqual(self.p1.get_absolute_url(), f'/{self.p1.id}/{self.p1.slug}/')

    def test_category_filtering_shows_only_matching_products(self):
        response = self.client.get(self.cat_robot.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        html = response.content.decode('utf-8')
        self.assertIn('Robot lắp ráp MiniBot', html)
        self.assertIn('Xe năng lượng mặt trời', html)
        self.assertNotIn('Bộ thí nghiệm tinh thể', html)
        self.assertNotIn('Sản phẩm ẩn', html)

    def test_product_detail_renders_distinct_products_and_related_items(self):
        r1 = self.client.get(self.p1.get_absolute_url())
        r2 = self.client.get(self.p2.get_absolute_url())
        self.assertEqual(r1.status_code, 200)
        self.assertEqual(r2.status_code, 200)
        self.assertTemplateUsed(r1, 'store/product/detail.html')

        html1 = r1.content.decode('utf-8')
        self.assertIn('Robot lắp ráp MiniBot', html1)
        self.assertIn('249.000 VNĐ', html1)
        self.assertIn('Còn hàng · 20 sản phẩm', html1)
        self.assertIn('Sản phẩm liên quan', html1)
        self.assertIn('Xe năng lượng mặt trời', html1)
        self.assertNotIn('Bộ thí nghiệm tinh thể', html1)
        self.assertIn('199.000 VNĐ', r2.content.decode('utf-8'))

    def test_out_of_stock_product_shows_disabled_cart_button_and_no_image_fallback(self):
        r3 = self.client.get(self.p3.get_absolute_url())
        self.assertEqual(r3.status_code, 200)
        html3 = r3.content.decode('utf-8')
        self.assertIn('Hết hàng', html3)
        self.assertIn('static/images/no_image.png', html3)
        self.assertIn('disabled', html3)

    def test_nonexistent_or_mismatched_or_hidden_urls_return_404(self):
        self.assertEqual(self.client.get('/99999/khong-ton-tai/').status_code, 404)
        self.assertEqual(self.client.get(f'/{self.p1.id}/sai-slug/').status_code, 404)
        self.assertEqual(self.client.get('/danh-muc-khong-ton-tai/').status_code, 404)
        self.assertEqual(self.client.get(self.p_hidden.get_absolute_url()).status_code, 404)
