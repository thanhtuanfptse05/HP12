# HobbyBox – Bài 8: Giao diện giỏ hàng và Navbar động

## Đã làm gì
- Hoàn thiện bảng giỏ hàng `store/templates/store/cart/detail.html` (ảnh, tên, form cập nhật số lượng, nút xóa, đơn giá/thành tiền/tổng VNĐ).
- Cập nhật `base.html` đổi Navbar theo `user.is_authenticated` và hiển thị thông báo `messages` theo từng cấp màu.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Khách:** `minhanh_stem` / `HobbyBox@2026`.
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. **Test Bảng giỏ hàng:** Thêm `Robot lắp ráp MiniBot` (số lượng `2`) và `Xe năng lượng mặt trời` (số lượng `1`) → vào `/cart/` kiểm tra ảnh, tên, giá VNĐ và tổng cộng `697.000 VNĐ`.
2. **Test Cập nhật & Xóa:** Đổi số lượng dòng đầu thành `3` rồi bấm **Cập nhật** → tổng tiền và badge Navbar tự cập nhật; bấm **Xóa** hết từng dòng → hiển thị trạng thái giỏ hàng trống.
3. **Test Navbar & Messages:** Đăng nhập sai tại `/login/` (thông báo đỏ), đăng nhập đúng `minhanh_stem` / `HobbyBox@2026` (Navbar đổi thành `Chào, minhanh_stem` kèm menu dropdown), đăng xuất hoặc đăng ký tài khoản mới.
4. **Test Danh mục / Chi tiết / Admin:** Kiểm tra lọc danh mục, 404 và đăng nhập `/admin/` (`admin` / `HobbyBox@2026`).
