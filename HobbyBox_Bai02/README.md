# HobbyBox – Bài 2: Trang Đăng ký, Đăng nhập

## Đã làm gì
- Tạo layout chung `store/templates/store/base.html` với Bootstrap 5.3.2 và `static/css/custom.css`.
- Tạo giao diện `store/templates/store/auth/login.html` và `register.html`.
- Cấu hình URL và view cơ bản trong `store/urls.py`, `store/views.py` (tạm điều hướng `/` → `/login/`).

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. Mở `http://127.0.0.1:8000/` → tự chuyển sang `http://127.0.0.1:8000/login/`.
2. Tại `/login/`, nhập thử dữ liệu bất kỳ (ví dụ `hocsinh01` / `123456`) rồi bấm **Đăng nhập** → hiện thông báo minh họa giao diện (chưa xử lý tài khoản thật ở Bài 2).
3. Bấm thử **Quên mật khẩu?**, **Đăng nhập bằng Google/Facebook** và link **Đăng ký ngay** → mở `/register/`, thử nhập dữ liệu form và kiểm tra responsive khi thu nhỏ trình duyệt.
