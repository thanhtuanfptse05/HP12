from decimal import Decimal
from pathlib import Path

from django.contrib import admin
from django.contrib.auth.models import User
from django.db import connection
from django.test import TestCase
from django.urls import reverse

from .admin import CategoryAdmin, ProductAdmin
from .models import Category, Product


class Lesson03AdminAndMediaTests(TestCase):
    """Kiểm tra cấu hình Django Admin, bảng CSDL, Media và giữ nguyên trang Bài 2."""

    def test_database_tables_exist(self):
        tables = connection.introspection.table_names()
        self.assertIn('store_category', tables)
        self.assertIn('store_product', tables)

    def test_admin_registration_and_options(self):
        self.assertIn(Category, admin.site._registry)
        self.assertIn(Product, admin.site._registry)
        self.assertIsInstance(admin.site._registry[Category], CategoryAdmin)
        self.assertIsInstance(admin.site._registry[Product], ProductAdmin)

        self.assertEqual(CategoryAdmin.list_display, ['name', 'slug'])
        self.assertEqual(CategoryAdmin.prepopulated_fields, {'slug': ('name',)})

        self.assertEqual(
            ProductAdmin.list_display,
            ['name', 'slug', 'price', 'stock', 'available'],
        )
        self.assertEqual(
            ProductAdmin.list_filter,
            ['available', 'created', 'updated', 'category'],
        )
        self.assertEqual(
            ProductAdmin.list_editable,
            ['price', 'stock', 'available'],
        )
        self.assertEqual(ProductAdmin.prepopulated_fields, {'slug': ('name',)})

    def test_admin_login_and_crud_changelist(self):
        User.objects.create_superuser(
            username='testadmin',
            email='testadmin@hobbybox.example',
            password='TestPassword123!',
        )
        logged_in = self.client.login(
            username='testadmin',
            password='TestPassword123!',
        )
        self.assertTrue(logged_in)

        cat = Category.objects.create(
            name='Robot và lắp ráp',
            slug='robot-va-lap-rap',
        )
        Product.objects.create(
            category=cat,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            price=Decimal('249000.00'),
            stock=20,
            available=True,
        )

        cat_list = self.client.get('/admin/store/category/')
        prod_list = self.client.get('/admin/store/product/')
        self.assertEqual(cat_list.status_code, 200)
        self.assertEqual(prod_list.status_code, 200)
        self.assertIn('Robot lắp ráp MiniBot', prod_list.content.decode('utf-8'))

    def test_lesson_02_pages_still_work(self):
        self.assertEqual(self.client.get(reverse('store:login')).status_code, 200)
        self.assertEqual(self.client.get(reverse('store:register')).status_code, 200)

    def test_demo_data_fixture_exists(self):
        fixture_path = Path(__file__).resolve().parent.parent / 'demo_data.json'
        self.assertTrue(fixture_path.is_file())
