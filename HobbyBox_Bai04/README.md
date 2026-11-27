# HobbyBox – Bài 4: Trang chủ sản phẩm

## Đã làm gì
- Viết view `product_list` trong `store/views.py` truy vấn `Category` và `Product.objects.filter(available=True)`.
- Tạo trang chủ `store/templates/store/product/list.html`, template filter `vnd` và ảnh mặc định `static/images/no_image.png`.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.
- **Dữ liệu mẫu:** 3 danh mục, 10 sản phẩm đang bán (`Bộ thí nghiệm mạch điện cơ bản` dùng ảnh `no_image.png`) và 1 sản phẩm ẩn (`available=False`).

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. Mở `http://127.0.0.1:8000/` → kiểm tra đủ 3 danh mục ở Sidebar, 10 sản phẩm hiển thị giá `VNĐ`, sản phẩm thiếu ảnh hiện `no_image.png` và sản phẩm `available=False` bị ẩn.
2. Đăng nhập `http://127.0.0.1:8000/admin/` (`admin` / `HobbyBox@2026`), thử đổi giá hoặc tắt `Available` của 1 sản phẩm → tải lại `/` để thấy giao diện tự cập nhật theo database.
