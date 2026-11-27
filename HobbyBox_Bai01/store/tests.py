from decimal import Decimal
from pathlib import Path

from django.apps import apps
from django.conf import settings
from django.db import IntegrityError, models
from django.test import TestCase
from django.urls import NoReverseMatch

from .models import Category, Product


class Lesson01SetupTests(TestCase):
    """Kiểm tra cấu hình nền tảng dự án HobbyBox ở Bài 1."""

    def test_store_app_is_registered(self):
        self.assertIn('store', settings.INSTALLED_APPS)
        self.assertTrue(apps.is_installed('store'))

    def test_default_sqlite_database_is_configured(self):
        db_engine = settings.DATABASES['default']['ENGINE']
        self.assertEqual(db_engine, 'django.db.backends.sqlite3')

    def test_initial_migration_file_exists(self):
        migration_file = (
            Path(settings.BASE_DIR) / 'store' / 'migrations' / '0001_initial.py'
        )
        self.assertTrue(migration_file.is_file())

    def test_docs_design_artifacts_exist(self):
        docs_dir = Path(settings.BASE_DIR) / 'docs'
        expected_files = [
            'mockup-homepage.png',
            'database-erd.png',
        ]
        for filename in expected_files:
            file_path = docs_dir / filename
            self.assertTrue(file_path.is_file(), f'Thiếu tài liệu: {filename}')
            self.assertGreater(file_path.stat().st_size, 0)

    def test_default_root_welcome_page_returns_200(self):
        # Trong Django khi DEBUG=True và chưa cấu hình URL gốc,
        # trang '/' hiển thị màn hình cài đặt Django thành công (HTTP 200).
        with self.settings(DEBUG=True):
            response = self.client.get('/')
        self.assertEqual(response.status_code, 200)


class CategoryAndProductModelTests(TestCase):
    """Kiểm tra đầy đủ cấu trúc trường, quan hệ và phương thức của Category & Product."""

    def test_category_fields_specification(self):
        id_field = Category._meta.get_field('id')
        name_field = Category._meta.get_field('name')
        slug_field = Category._meta.get_field('slug')

        self.assertIsInstance(id_field, models.AutoField)
        self.assertTrue(id_field.primary_key)

        self.assertIsInstance(name_field, models.CharField)
        self.assertEqual(name_field.max_length, 100)
        self.assertTrue(name_field.db_index)

        self.assertIsInstance(slug_field, models.SlugField)
        self.assertEqual(slug_field.max_length, 100)
        self.assertTrue(slug_field.unique)

    def test_product_fields_specification(self):
        id_field = Product._meta.get_field('id')
        category_field = Product._meta.get_field('category')
        name_field = Product._meta.get_field('name')
        slug_field = Product._meta.get_field('slug')
        image_field = Product._meta.get_field('image')
        desc_field = Product._meta.get_field('description')
        price_field = Product._meta.get_field('price')
        stock_field = Product._meta.get_field('stock')
        available_field = Product._meta.get_field('available')
        created_field = Product._meta.get_field('created')
        updated_field = Product._meta.get_field('updated')

        self.assertIsInstance(id_field, models.AutoField)
        self.assertTrue(id_field.primary_key)

        self.assertIsInstance(category_field, models.ForeignKey)
        self.assertEqual(category_field.related_model, Category)
        self.assertEqual(category_field.remote_field.related_name, 'products')
        self.assertEqual(category_field.remote_field.on_delete, models.CASCADE)

        self.assertIsInstance(name_field, models.CharField)
        self.assertEqual(name_field.max_length, 200)
        self.assertTrue(name_field.db_index)

        self.assertIsInstance(slug_field, models.SlugField)
        self.assertEqual(slug_field.max_length, 200)
        self.assertTrue(slug_field.db_index)

        self.assertIsInstance(image_field, models.ImageField)
        self.assertEqual(image_field.upload_to, 'products/%Y/%m/%d')
        self.assertTrue(image_field.blank)

        self.assertIsInstance(desc_field, models.TextField)
        self.assertTrue(desc_field.blank)

        self.assertIsInstance(price_field, models.DecimalField)
        self.assertEqual(price_field.max_digits, 10)
        self.assertEqual(price_field.decimal_places, 2)

        self.assertIsInstance(stock_field, models.PositiveIntegerField)

        self.assertIsInstance(available_field, models.BooleanField)
        self.assertTrue(available_field.default)

        self.assertIsInstance(created_field, models.DateTimeField)
        self.assertTrue(created_field.auto_now_add)

        self.assertIsInstance(updated_field, models.DateTimeField)
        self.assertTrue(updated_field.auto_now)

    def test_category_and_product_crud_and_cascade(self):
        category = Category.objects.create(
            name='Robot và lắp ráp',
            slug='robot-va-lap-rap',
        )
        product = Product.objects.create(
            category=category,
            name='Robot lắp ráp MiniBot',
            slug='robot-lap-rap-minibot',
            price=Decimal('249000.00'),
            stock=20,
        )

        self.assertEqual(str(category), 'Robot và lắp ráp')
        self.assertEqual(str(product), 'Robot lắp ráp MiniBot')
        self.assertTrue(product.available)
        self.assertEqual(product.description, '')
        self.assertIsNotNone(product.created)
        self.assertIsNotNone(product.updated)
        self.assertEqual(category.products.count(), 1)
        self.assertEqual(category.products.first(), product)

        # Kiểm tra hành vi CASCADE khi xóa Category
        category.delete()
        self.assertEqual(Product.objects.count(), 0)

    def test_category_slug_uniqueness(self):
        Category.objects.create(
            name='Khám phá khoa học',
            slug='kham-pha-khoa-hoc',
        )
        with self.assertRaises(IntegrityError):
            Category.objects.create(
                name='Khoa học trùng slug',
                slug='kham-pha-khoa-hoc',
            )

    def test_get_absolute_url_defined_for_lesson_05(self):
        category = Category.objects.create(
            name='Thủ công sáng tạo',
            slug='thu-cong-sang-tao',
        )
        product = Product.objects.create(
            category=category,
            name='Mô hình gỗ 3D',
            slug='mo-hinh-go-3d',
            price=Decimal('129000.00'),
            stock=30,
        )
        self.assertTrue(callable(category.get_absolute_url))
        self.assertTrue(callable(product.get_absolute_url))

        # Ở Bài 1 chưa tạo URL store:product_list_by_category và store:product_detail
        # nên gọi reverse sẽ báo NoReverseMatch đúng phạm vi giáo trình.
        with self.assertRaises(NoReverseMatch):
            category.get_absolute_url()
        with self.assertRaises(NoReverseMatch):
            product.get_absolute_url()
