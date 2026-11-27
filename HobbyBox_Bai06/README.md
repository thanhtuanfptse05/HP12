# HobbyBox – Bài 6: Chức năng thêm vào giỏ hàng

## Đã làm gì
- Tạo `CartAddProductForm` trong `store/forms.py`.
- Tạo lớp `Cart` (`__init__`, `add`, `save`) lưu giỏ hàng vào `request.session['cart']`.
- Thêm `cart_add`, `cart_detail` và trang giỏ hàng tạm `store/templates/store/cart/detail.html`.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. Mở `/1/robot-lap-rap-minibot/`, chọn số lượng `2` rồi bấm **Thêm vào giỏ hàng** → chuyển sang `/cart/` và hiển thị `{'1': {'quantity': 2, 'price': '249000.00'}}`.
2. Bấm **Tiếp tục mua sắm**, chọn thêm `Xe năng lượng mặt trời` (`/2/xe-nang-luong-mat-troi/`) số lượng `1` → kiểm tra `/cart/` lưu cả 2 sản phẩm trong session.
3. Thử mở trực tiếp `http://127.0.0.1:8000/cart/add/1/` bằng trình duyệt (GET) → trả về HTTP 405 (chỉ nhận POST).
4. Kiểm tra lọc danh mục ở `/`, trang chi tiết/404 và `/admin/` (`admin` / `HobbyBox@2026`).
