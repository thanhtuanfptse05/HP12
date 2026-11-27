from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Category, Product


class Lesson08CartUIAndRegressionTests(TestCase):
    """Kiểm thử bảng giỏ hàng, Navbar động, messages đa cấp màu (Bài 8) và hồi quy Bài 1–7."""

    def setUp(self):
        self.cat = Category.objects.create(name='Khám phá khoa học', slug='kham-pha-khoa-hoc')
        self.p1 = Product.objects.create(
            category=self.cat,
            name='Bộ thí nghiệm nuôi tinh thể',
            slug='bo-thi-nghiem-nuoi-tinh-the',
            price=Decimal('179000.00'),
            stock=12,
            available=True,
        )
        self.p2 = Product.objects.create(
            category=self.cat,
            name='Mô hình hệ mặt trời',
            slug='mo-hinh-he-mat-troi',
            price=Decimal('225000.00'),
            stock=8,
            available=True,
        )

    def test_catalog_detail_404_and_admin_regression(self):
        self.assertEqual(self.client.get(reverse('store:product_list')).status_code, 200)
        self.assertEqual(self.client.get(self.cat.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get(self.p1.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get('/99999/khong-ton-tai/').status_code, 404)

        User.objects.create_superuser('admin_b8', 'admin@example.com', 'AdminPass123!')
        self.client.login(username='admin_b8', password='AdminPass123!')
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)

    def test_cart_page_renders_table_vnd_prices_and_controls(self):
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2}, follow=True)
        res = self.client.post(reverse('store:cart_add', args=[self.p2.id]), {'quantity': 1}, follow=True)

        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Bộ thí nghiệm nuôi tinh thể')
        self.assertContains(res, 'Mô hình hệ mặt trời')
        self.assertContains(res, '179.000 VNĐ')
        self.assertContains(res, '358.000 VNĐ')
        self.assertContains(res, '583.000 VNĐ')
        self.assertContains(res, reverse('store:cart_remove', args=[self.p1.id]))
        self.assertContains(res, 'alert-success')

        upd_res = self.client.post(
            reverse('store:cart_add', args=[self.p1.id]),
            {'quantity': 3, 'update': True},
            follow=True,
        )
        self.assertContains(upd_res, '537.000 VNĐ')
        self.assertContains(upd_res, '762.000 VNĐ')

        self.client.get(reverse('store:cart_remove', args=[self.p1.id]))
        rem_res = self.client.get(reverse('store:cart_remove', args=[self.p2.id]), follow=True)
        self.assertContains(rem_res, 'Giỏ hàng của bạn đang trống')
        self.assertContains(rem_res, 'alert-info')

    def test_register_login_logout_and_navbar_states(self):
        guest_res = self.client.get(reverse('store:product_list'))
        self.assertContains(guest_res, reverse('store:login'))
        self.assertContains(guest_res, reverse('store:register'))
        self.assertNotContains(guest_res, 'Chào,')

        reg_res = self.client.post(
            reverse('store:register'),
            {
                'username': 'nam_stem',
                'password1': 'StrongPassword2026!',
                'password2': 'StrongPassword2026!',
            },
            follow=True,
        )
        self.assertContains(reg_res, 'Chào, nam_stem')
        self.assertContains(reg_res, reverse('store:logout'))

        out_res = self.client.get(reverse('store:logout'), follow=True)
        self.assertNotContains(out_res, 'Chào, nam_stem')
        self.assertContains(out_res, 'Bạn đã đăng xuất')

    def test_invalid_login_renders_danger_message_alert(self):
        res = self.client.post(reverse('store:login'), {'username': 'nobody', 'password': 'wrong'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'alert-danger')
