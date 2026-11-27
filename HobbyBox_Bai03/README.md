# HobbyBox – Bài 3: Cơ sở dữ liệu và Django Admin

## Đã làm gì
- Cấu hình `CategoryAdmin` và `ProductAdmin` trong `store/admin.py` (`prepopulated_fields`, `list_filter`, `list_editable`).
- Cấu hình `MEDIA_URL`, `MEDIA_ROOT` trong `hobbybox/settings.py` và URL phục vụ ảnh.
- Nạp sẵn dữ liệu mẫu trong `db.sqlite3` (kèm bản sao lưu `demo_data.json`).

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Admin:** `admin` / `HobbyBox@2026` *(hoặc tự tạo mới bằng `python manage.py createsuperuser`)*.
- **Dữ liệu mẫu:** 3 danh mục và 11 sản phẩm (9 sản phẩm có ảnh, 1 sản phẩm thiếu ảnh `Bộ thí nghiệm mạch điện cơ bản`, 1 sản phẩm ẩn `Bộ lắp ráp cầu gỗ tạm ngưng`).

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. Mở `http://127.0.0.1:8000/admin/`, đăng nhập bằng `admin` / `HobbyBox@2026`.
2. Vào **Categorys**: kiểm tra đủ 3 danh mục.
3. Vào **Products**: kiểm tra đủ 11 sản phẩm; thử sửa nhanh `Price` / `Stock` / `Available` rồi bấm **Save**; thử lọc theo `Category` & `Available` bên phải; bấm **Add product** gõ tên mới để kiểm tra `Slug` tự điền và bấm vào link ảnh để mở ảnh qua `/media/...`.
4. Kiểm tra `/login/` và `/register/` vẫn truy cập bình thường.
