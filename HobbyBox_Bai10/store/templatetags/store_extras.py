from django import template

register = template.Library()


@register.filter
def vnd(value):
    """Định dạng số tiền sang chuẩn VNĐ (ví dụ: 249.000 VNĐ)."""
    try:
        amount = int(float(value))
    except (TypeError, ValueError):
        return value
    return f'{amount:,}'.replace(',', '.') + ' VNĐ'
