from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import CartAddProductForm, OrderCreateForm
from .models import Category, Order, OrderItem, Product


def _apply_form_input_styles(form):
    for field in form.fields.values():
        field.widget.attrs.update({'class': 'form-control hb-input'})


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Đăng ký thành công! Chào mừng {user.username} đến với HobbyBox.')
            return redirect('store:product_list')
        messages.error(request, 'Đăng ký không thành công. Vui lòng kiểm tra lại thông tin.')
    else:
        form = UserCreationForm()
    _apply_form_input_styles(form)
    return render(request, 'store/auth/register.html', {'register_form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f'Chào mừng bạn quay trở lại, {username}.')
                return redirect('store:product_list')
        messages.error(request, 'Tên đăng nhập hoặc mật khẩu không đúng.')
    else:
        form = AuthenticationForm()
    _apply_form_input_styles(form)
    return render(request, 'store/auth/login.html', {'login_form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'Bạn đã đăng xuất.')
    return redirect('store:product_list')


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
    cart_product_form = CartAddProductForm()

    context = {
        'product': product,
        'related_products': related_products,
        'cart_product_form': cart_product_form,
    }
    return render(request, 'store/product/detail.html', context)


@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id, available=True)
    form = CartAddProductForm(request.POST)
    if form.is_valid() and product.stock > 0:
        cd = form.cleaned_data
        cart.add(
            product=product,
            quantity=cd['quantity'],
            update_quantity=cd['update'],
        )
        if cd['update']:
            messages.success(request, f'Đã cập nhật số lượng "{product.name}" trong giỏ hàng.')
        else:
            messages.success(request, f'Đã thêm "{product.name}" vào giỏ hàng.')
    return redirect('store:cart_detail')


def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.info(request, f'Đã xóa "{product.name}" khỏi giỏ hàng.')
    return redirect('store:cart_detail')


def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        item['update_quantity_form'] = CartAddProductForm(
            initial={'quantity': item['quantity'], 'update': True}
        )
    return render(request, 'store/cart/detail.html', {'cart': cart})


def order_create(request):
    cart = Cart(request)
    if not cart:
        messages.info(request, 'Giỏ hàng của bạn đang trống, hãy chọn sản phẩm trước khi thanh toán.')
        return redirect('store:product_list')

    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            order.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity'],
                )
            cart.clear()
            return render(request, 'store/order/created.html', {'order': order})
        messages.error(request, 'Vui lòng kiểm tra lại thông tin giao hàng.')
    else:
        if request.user.is_authenticated:
            initial_data = {
                'first_name': request.user.first_name,
                'last_name': request.user.last_name,
                'email': request.user.email,
            }
            form = OrderCreateForm(initial=initial_data)
        else:
            form = OrderCreateForm()
    return render(request, 'store/order/create.html', {'cart': cart, 'form': form})


@login_required(login_url='store:login')
def order_history(request):
    orders = (
        Order.objects.filter(user=request.user)
        .prefetch_related('items__product')
        .order_by('-created')
    )
    return render(request, 'store/order/history.html', {'orders': orders})
