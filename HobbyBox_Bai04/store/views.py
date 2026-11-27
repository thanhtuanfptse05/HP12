from django.shortcuts import render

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


def product_list(request):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True).order_by('id')
    context = {
        'categories': categories,
        'products': products,
    }
    return render(request, 'store/product/list.html', context)
