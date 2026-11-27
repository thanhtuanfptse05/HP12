# HobbyBox – Bài 9: Trang thanh toán – Form và Dữ liệu

## Đã làm gì
- Thêm model `Order` và `OrderItem` trong `store/models.py`, tạo và áp dụng migration `0002_order_orderitem.py`.
- Tạo `OrderCreateForm` (`ModelForm`) trong `store/forms.py`.
- Thêm URL `/order/create/` và giao diện 2 cột `store/templates/store/order/create.html` (tự điền thông tin cho người dùng đã đăng nhập).

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Khách (đã điền sẵn Họ tên & Email để test tự điền):** `minhanh_stem` / `HobbyBox@2026`.
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. **Test giỏ trống:** Mở thẳng `http://127.0.0.1:8000/order/create/` khi giỏ hàng đang trống → tự chuyển về `/` kèm thông báo nhắc chọn sản phẩm.
2. **Test tự điền cho user đã đăng nhập:** Đăng nhập `minhanh_stem` / `HobbyBox@2026`, thêm 2 sản phẩm vào giỏ → vào `/cart/` → bấm **Tiến hành thanh toán** → kiểm tra các ô `Họ và tên đệm`, `Tên`, `Email` được điền sẵn (`Nguyễn`, `Minh Anh`, `minhanh@example.com`) và cột phải khớp tổng tiền VNĐ.
3. **Test khách chưa đăng nhập:** Đăng xuất, thêm sản phẩm rồi vào `/order/create/` → form để trống để khách tự nhập.
4. **Kiểm tra Admin & các trang cũ:** Vào `/admin/` (`admin` / `HobbyBox@2026`) kiểm tra danh mục/sản phẩm, giỏ hàng và danh sách sản phẩm.
