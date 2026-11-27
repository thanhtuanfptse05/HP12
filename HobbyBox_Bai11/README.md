# HobbyBox – Bài 11: Hoàn thiện và Chuẩn bị triển khai

## Đã làm gì
- Cài đặt `gunicorn` và `whitenoise`, cập nhật `requirements.txt`.
- Cấu hình `WhiteNoiseMiddleware`, `STATIC_ROOT`, `ALLOWED_HOSTS`, `DJANGO_DEBUG` trong `hobbybox/settings.py` và thu thập file tĩnh vào `staticfiles/`.
- Chuẩn bị dàn ý báo cáo tại `docs/presentation-outline.md`.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Khách:** `minhanh_stem` / `HobbyBox@2026` *(hoặc đăng ký mới tại `/register/`)*.
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.
- **Địa chỉ giao hàng mẫu:** `Số 12 Xuân Thủy, Cầu Giấy` | `100000` | `Hà Nội`.

## Cách chạy và test toàn bộ hệ thống
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py check
python manage.py collectstatic --noinput
python manage.py test -v 2
python manage.py runserver
```
1. **Test luồng khách hàng (từ A–Z):**
   - Tại `/` kiểm tra 10 sản phẩm và lọc từng danh mục; vào chi tiết `/1/robot-lap-rap-minibot/` xem sản phẩm liên quan; thử URL sai `/99999/sai/` kiểm tra 404.
   - Đăng nhập `minhanh_stem` / `HobbyBox@2026` (hoặc đăng ký mới tại `/register/`).
   - Thêm 2 sản phẩm vào giỏ → mở `/cart/` sửa số lượng/xóa bớt → bấm **Tiến hành thanh toán** → đặt hàng tại `/order/create/` → xác nhận giỏ về `0` và kiểm tra `/orders/`.
2. **Test quản trị Admin (`/admin/`):**
   - Đăng nhập `http://127.0.0.1:8000/admin/` bằng `admin` / `HobbyBox@2026`.
   - Kiểm tra **Categorys**, **Products** (thử sửa giá/tồn kho) và **Orders** (mở đơn hàng xem inline items, bật **Paid** → Save → quay lại `/orders/` đối chiếu trạng thái).
3. **Test chế độ tắt Debug (`DEBUG=False` trên Windows):**
   - Chạy `$env:DJANGO_DEBUG="False"` rồi `python manage.py runserver --insecure`.
   - Mở thử URL sai `http://127.0.0.1:8000/khong-ton-tai/` → hiển thị trang `Not Found` gọn gàng, không lộ thông tin debug.
   - Sau khi test xong, gõ `Remove-Item Env:DJANGO_DEBUG` để quay lại mặc định.
