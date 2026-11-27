from decimal import Decimal

from django.contrib.auth.models import User
from django.test import RequestFactory, TestCase
from django.urls import reverse

from .cart import Cart
from .models import Category, Product


class Lesson07BackendAndRegressionTests(TestCase):
    """Kiểm thử Cart OOP, Context Processor, Auth Django (Bài 7) và hồi quy Bài 1–6."""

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

    def test_catalog_detail_404_and_admin_regression(self):
        self.assertEqual(self.client.get(reverse('store:product_list')).status_code, 200)
        self.assertEqual(self.client.get(self.cat.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get(self.p1.get_absolute_url()).status_code, 200)
        self.assertEqual(self.client.get('/99999/sai-slug/').status_code, 404)

        User.objects.create_superuser('admin_b7', 'admin@example.com', 'AdminPass123!')
        self.client.login(username='admin_b7', password='AdminPass123!')
        self.assertEqual(self.client.get('/admin/store/product/').status_code, 200)

    def test_cart_methods_iter_len_total_remove_and_clear(self):
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 2})
        self.client.post(reverse('store:cart_add', args=[self.p2.id]), {'quantity': 1})

        home_res = self.client.get(reverse('store:product_list'))
        self.assertEqual(len(home_res.context['cart']), 3)
        self.assertEqual(home_res.context['cart'].get_total_price(), Decimal('697000.00'))
        self.assertContains(home_res, '<span class="hb-cart-badge">3</span>')

        items = list(home_res.context['cart'])
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0]['product'], self.p1)
        self.assertEqual(items[0]['total_price'], Decimal('498000.00'))

        rem_res = self.client.get(reverse('store:cart_remove', args=[self.p1.id]))
        self.assertRedirects(rem_res, reverse('store:cart_detail'))

        after_res = self.client.get(reverse('store:product_list'))
        self.assertEqual(len(after_res.context['cart']), 1)
        self.assertEqual(after_res.context['cart'].get_total_price(), Decimal('199000.00'))

    def test_cart_clear_empties_session(self):
        self.client.post(reverse('store:cart_add', args=[self.p1.id]), {'quantity': 1})
        req = RequestFactory().get('/')
        req.session = self.client.session
        cart = Cart(req)
        self.assertEqual(len(cart), 1)
        cart.clear()
        self.assertEqual(len(cart), 0)
        self.assertEqual(list(cart), [])

    def test_register_creates_user_logs_in_and_updates_navbar(self):
        res = self.client.post(
            reverse('store:register'),
            {
                'username': 'hocsinh_stem',
                'password1': 'HobbyBox#2026',
                'password2': 'HobbyBox#2026',
            },
            follow=True,
        )
        self.assertEqual(res.status_code, 200)
        self.assertTrue(User.objects.filter(username='hocsinh_stem').exists())
        self.assertTrue(res.context['user'].is_authenticated)
        self.assertContains(res, 'Chào, hocsinh_stem')
        self.assertContains(res, 'Đăng ký thành công')

    def test_login_logout_flow_and_invalid_password(self):
        User.objects.create_user(username='minhanh', password='StemPassword99!')
        bad_res = self.client.post(reverse('store:login'), {'username': 'minhanh', 'password': 'sai'})
        self.assertEqual(bad_res.status_code, 200)
        self.assertFalse(bad_res.context['user'].is_authenticated)
        self.assertContains(bad_res, 'Tên đăng nhập hoặc mật khẩu không đúng')

        ok_res = self.client.post(
            reverse('store:login'),
            {'username': 'minhanh', 'password': 'StemPassword99!'},
            follow=True,
        )
        self.assertTrue(ok_res.context['user'].is_authenticated)
        self.assertContains(ok_res, 'Chào mừng bạn quay trở lại, minhanh')

        out_res = self.client.get(reverse('store:logout'), follow=True)
        self.assertFalse(out_res.context['user'].is_authenticated)
        self.assertContains(out_res, 'Bạn đã đăng xuất')
