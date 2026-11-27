# HobbyBox – Bài 1: Tìm hiểu Website bán hàng

## Đã làm gì
- Thiết kế mockup trang chủ (`docs/mockup-homepage.png`) và sơ đồ database (`docs/database-erd.png`).
- Khởi tạo project Django `hobbybox` và app `store`.
- Tạo 2 model `Category`, `Product` trong `store/models.py` cùng migration `0001_initial.py`.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test -v 2
python manage.py runserver
```
- Mở `http://127.0.0.1:8000/` → hiển thị màn hình cài đặt Django 4.2 thành công.
- Mở `docs/mockup-homepage.png` và `docs/database-erd.png` để kiểm tra bản thiết kế.
