from decimal import Decimal

from django.conf import settings
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class Lesson06CartAddAndRegressionTests(TestCase):
    """Kiểm thử thêm giỏ hàng bằng Form/Session (Bài 6) và hồi quy Bài 1–5."""

    def setUp(self):
        self.cat_robot = Category.objects.create(name='Robot và lắp ráp', slug='robot-va-lap-rap')
        self.cat_sci = Category.objects.create(name='Khám phá khoa học', slug='kham-pha-khoa-hoc')
        self.p1 = Product.objects.create(
            category=self.cat_robot,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            description='Bộ robot cơ bản dành cho học sinh.',
            price=Decimal('249000.00'),
            stock=12,
            available=True,
        )
        self.p2 = Product.objects.create(
            category=self.cat_robot,
            name='Xe năng lượng mặt trời',
            slug='xe-nang-luong-mat-troi',
            price=Decimal('199000.00'),
            stock=8,
            available=True,
        )
        self.p3 = Product.objects.create(
            category=self.cat_sci,
            name='Kính lúp khám phá',
            slug='kinh-lup-kham-pha',
            price=Decimal('89000.00'),
            stock=5,
            available=True,
        )
        self.p_out = Product.objects.create(
            category=self.cat_robot,
            name='Bộ thí nghiệm tạm hết',
            slug='bo-thi-nghiem-tam-het',
            price=Decimal('150000.00'),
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

    def test_catalog_category_detail_auth_and_admin_regression(self):
        self.assertEqual(self.client.get(reverse('store:product_list')).status_code, 200)
        cat_res = self.client.get(self.cat_robot.get_absolute_url())
        self.assertContains(cat_res, 'Robot lắp ráp MiniBot')
        self.assertNotContains(cat_res, 'Kính lúp khám phá')
        self.assertEqual(self.client.get('/99999/khong-ton-tai/').status_code, 404)
        self.assertEqual(self.client.get(reverse('store:login')).status_code, 200)

        User.objects.create_superuser('admin_b6', 'admin@example.com', 'AdminPass123!')
        self.client.login(username='admin_b6', password='AdminPass123!')
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)

    def test_detail_page_renders_cart_form_and_related_products(self):
        res = self.client.get(self.p1.get_absolute_url())
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, reverse('store:cart_add', args=[self.p1.id]))
        self.assertContains(res, 'name="quantity"')
        self.assertContains(res, 'Xe năng lượng mặt trời')

    def test_post_cart_add_stores_item_in_session_and_redirects(self):
        url = reverse('store:cart_add', args=[self.p1.id])
        res = self.client.post(url, {'quantity': 2, 'update': False})
        self.assertRedirects(res, reverse('store:cart_detail'))

        cart_data = self.client.session.get(settings.CART_SESSION_ID)
        self.assertEqual(cart_data[str(self.p1.id)]['quantity'], 2)
        self.assertEqual(cart_data[str(self.p1.id)]['price'], '249000.00')

        self.client.post(url, {'quantity': 3, 'update': False})
        self.assertEqual(self.client.session[settings.CART_SESSION_ID][str(self.p1.id)]['quantity'], 5)

        self.client.post(url, {'quantity': 1, 'update': True})
        self.assertEqual(self.client.session[settings.CART_SESSION_ID][str(self.p1.id)]['quantity'], 1)

    def test_cart_add_rejects_get_and_invalid_items(self):
        self.assertEqual(self.client.get(reverse('store:cart_add', args=[self.p1.id])).status_code, 405)
        self.assertEqual(self.client.post(reverse('store:cart_add', args=[self.p_hidden.id]), {'quantity': 1}).status_code, 404)
        self.assertEqual(self.client.post(reverse('store:cart_add', args=[99999]), {'quantity': 1}).status_code, 404)

    def test_invalid_quantity_or_zero_stock_is_not_added(self):
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 0, 'update': False})
        self.assertEqual(self.client.session.get(settings.CART_SESSION_ID), {})
        self.client.post(reverse('store:cart_add', args=[self.p_out.id]), {'quantity': 1, 'update': False})
        self.assertEqual(self.client.session.get(settings.CART_SESSION_ID), {})

    def test_cart_detail_page_renders_empty_and_filled_states(self):
        res_empty = self.client.get(reverse('store:cart_detail'))
        self.assertContains(res_empty, 'hiện đang trống')
        self.client.post(reverse('store:cart_add', args=[self.p2.id]), {'quantity': 2})
        res_filled = self.client.get(reverse('store:cart_detail'))
        self.assertContains(res_filled, str(self.p2.id))
        self.assertContains(res_filled, '199000.00')
