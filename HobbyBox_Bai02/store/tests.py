from pathlib import Path

from django.conf import settings
from django.test import TestCase
from django.urls import resolve, reverse

from .models import Category, Product


class Lesson02AuthUITests(TestCase):
    """Kiểm tra URL, View, Template kế thừa và giao diện Đăng nhập/Đăng ký Bài 2."""

    def test_models_from_lesson_01_remain_intact(self):
        self.assertTrue(hasattr(Category, 'get_absolute_url'))
        self.assertTrue(hasattr(Product, 'get_absolute_url'))
        migration_file = (
            Path(settings.BASE_DIR) / 'store' / 'migrations' / '0001_initial.py'
        )
        self.assertTrue(migration_file.is_file())

    def test_login_and_register_urls_resolve(self):
        login_url = reverse('store:login')
        register_url = reverse('store:register')
        self.assertEqual(login_url, '/login/')
        self.assertEqual(register_url, '/register/')
        self.assertEqual(resolve('/login/').view_name, 'store:login')
        self.assertEqual(resolve('/register/').view_name, 'store:register')

    def test_root_temporarily_redirects_to_login(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], '/login/')

    def test_login_page_renders_with_base_and_required_elements(self):
        response = self.client.get(reverse('store:login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'store/base.html')
        self.assertTemplateUsed(response, 'store/auth/login.html')
        content = response.content.decode('utf-8')
        self.assertIn('Hobby', content)
        self.assertIn('Khám phá – Sáng tạo – Học hỏi', content)
        self.assertIn('csrfmiddlewaretoken', content)
        self.assertIn('type="password"', content)
        self.assertIn('Quên mật khẩu?', content)
        self.assertIn('Đăng nhập bằng Google', content)
        self.assertIn('Đăng nhập bằng Facebook', content)
        self.assertIn('minh họa', content)
        self.assertIn('/register/', content)

    def test_register_page_renders_with_base_and_required_elements(self):
        response = self.client.get(reverse('store:register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'store/base.html')
        self.assertTemplateUsed(response, 'store/auth/register.html')
        content = response.content.decode('utf-8')
        self.assertIn('Đăng ký tài khoản', content)
        self.assertIn('Xác nhận mật khẩu', content)
        self.assertIn('name="password2"', content)
        self.assertIn('csrfmiddlewaretoken', content)
        self.assertIn('Đăng ký bằng Google', content)
        self.assertIn('Đăng ký bằng Facebook', content)
        self.assertIn('/login/', content)

    def test_post_shows_honest_demo_notice_without_fake_success(self):
        resp_login = self.client.post(
            reverse('store:login'),
            {'username': 'hocsinh', 'password': 'secret'},
        )
        self.assertEqual(resp_login.status_code, 200)
        body_login = resp_login.content.decode('utf-8')
        self.assertIn('minh họa giao diện', body_login)
        self.assertNotIn('Đăng nhập thành công', body_login)

        resp_reg = self.client.post(
            reverse('store:register'),
            {'username': 'hocsinh', 'password': 'secret', 'password2': 'secret'},
        )
        self.assertEqual(resp_reg.status_code, 200)
        body_reg = resp_reg.content.decode('utf-8')
        self.assertIn('minh họa giao diện', body_reg)
        self.assertNotIn('Đăng ký thành công', body_reg)

    def test_static_bootstrap_and_custom_css_files_exist(self):
        base = Path(settings.BASE_DIR)
        self.assertTrue((base / 'static' / 'css' / 'custom.css').is_file())
        self.assertTrue((base / 'static' / 'vendor' / 'bootstrap' / 'css' / 'bootstrap.min.css').is_file())
        self.assertTrue((base / 'static' / 'vendor' / 'bootstrap' / 'js' / 'bootstrap.bundle.min.js').is_file())
