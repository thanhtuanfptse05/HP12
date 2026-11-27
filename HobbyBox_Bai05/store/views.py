from django.shortcuts import get_object_or_404, render

from .models import Category, Product


def register_view(request):
    context = {
        'demo_notice': request.method == 'POST',
    }
    return render(request, 'store/auth/register.html', context)


def login_view(request):
    context = {
        'demo_notice': request.method == 'POST',
    }
    return render(request, 'store/auth/login.html', context)


def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True).order_by('id')

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    context = {
        'category': category,
        'categories': categories,
        'products': products,
    }
    return render(request, 'store/product/list.html', context)


def product_detail(request, id, slug):
    product = get_object_or_404(
        Product,
        id=id,
        slug=slug,
        available=True,
    )
    related_products = Product.objects.filter(
        category=product.category,
        available=True,
    ).exclude(id=product.id).order_by('id')[:4]

    context = {
        'product': product,
        'related_products': related_products,
        'cart_demo_notice': request.method == 'POST',
    }
    return render(request, 'store/product/detail.html', context)
