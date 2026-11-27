from django import forms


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
