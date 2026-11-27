from django.contrib import admin

from .models import Category, Product

admin.site.site_header = 'HobbyBox Administration'
admin.site.site_title = 'HobbyBox Admin'
admin.site.index_title = 'Quản trị kho hàng HobbyBox'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'price', 'stock', 'available']
    list_filter = ['available', 'created', 'updated', 'category']
    list_editable = ['price', 'stock', 'available']
    prepopulated_fields = {'slug': ('name',)}
