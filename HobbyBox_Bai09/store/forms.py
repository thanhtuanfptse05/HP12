from django import forms

from .models import Order


class CartAddProductForm(forms.Form):
    """Form xác thực số lượng khi thêm sản phẩm vào giỏ hàng."""

    quantity = forms.IntegerField(
        min_value=1,
        max_value=20,
        initial=1,
        widget=forms.NumberInput(
            attrs={
                'class': 'form-control hb-qty-input',
                'min': 1,
                'max': 20,
            }
        ),
    )
    update = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput,
    )


class OrderCreateForm(forms.ModelForm):
    """ModelForm thu thập thông tin giao hàng từ model Order."""

    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'address', 'postal_code', 'city']
        labels = {
            'first_name': 'Tên',
            'last_name': 'Họ và tên đệm',
            'email': 'Email nhận thông báo',
            'address': 'Địa chỉ nhận hàng',
            'postal_code': 'Mã bưu chính',
            'city': 'Tỉnh / Thành phố',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control hb-input', 'placeholder': 'Ví dụ: Minh Anh'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control hb-input', 'placeholder': 'Ví dụ: Nguyễn'}),
            'email': forms.EmailInput(attrs={'class': 'form-control hb-input', 'placeholder': 'minhanh@example.com'}),
            'address': forms.TextInput(attrs={'class': 'form-control hb-input', 'placeholder': 'Số nhà, đường, phường/xã'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control hb-input', 'placeholder': '100000'}),
            'city': forms.TextInput(attrs={'class': 'form-control hb-input', 'placeholder': 'Hà Nội'}),
        }
