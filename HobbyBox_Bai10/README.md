# HobbyBox – Bài 10: Xử lý đặt hàng và Lịch sử đơn hàng

## Đã làm gì
- Hoàn thiện `POST` cho `order_create`: lưu `Order` và các `OrderItem`, xóa giỏ hàng (`cart.clear()`) và hiển thị `store/templates/store/order/created.html`.
- Thêm trang lịch sử & tình trạng đơn hàng `/orders/` (`store/templates/store/order/history.html`) nối vào menu Navbar.
- Đăng ký `OrderAdmin` và `OrderItemInline` trong `store/admin.py`.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Khách:** `minhanh_stem` / `HobbyBox@2026` *(đã có sẵn Họ, Tên, Email)*.
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.
- **Địa chỉ mẫu nhập khi đặt hàng:** `Số 12 Xuân Thủy, Cầu Giấy` | Mã bưu chính: `100000` | Thành phố: `Hà Nội`.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. **Test luồng Đặt hàng (đã đăng nhập):**
   - Đăng nhập `/login/` bằng `minhanh_stem` / `HobbyBox@2026`.
   - Thêm 2 sản phẩm vào giỏ → mở `/cart/` (thử cập nhật số lượng) → bấm **Tiến hành thanh toán**.
   - Tại `/order/create/`, thử bỏ trống địa chỉ rồi bấm **Đặt hàng** để kiểm tra báo lỗi form; sau đó nhập đủ địa chỉ mẫu (`Số 12 Xuân Thủy, Cầu Giấy`, `100000`, `Hà Nội`) và bấm **Đặt hàng**.
   - Kết quả: hiện trang cảm ơn với mã đơn `#1`, tóm tắt đơn hàng VNĐ và badge giỏ hàng trên Navbar quay về `0`.
2. **Test Lịch sử đơn hàng & Phân quyền:**
   - Bấm `Chào, minhanh_stem` → **Lịch sử đơn hàng** (`/orders/`) → thấy đơn `#1` ở trạng thái *Đang xử lý / Chờ giao hàng*.
   - Đăng xuất rồi truy cập `/orders/` → tự chuyển về `/login/`.
   - Đặt thêm 1 đơn ở chế độ khách chưa đăng nhập để kiểm tra vẫn đặt hàng thành công.
3. **Test đối chiếu trong Django Admin (`/admin/`):**
   - Mở `http://127.0.0.1:8000/admin/`, đăng nhập bằng `admin` / `HobbyBox@2026`.
   - Vào **Orders** → mở chi tiết đơn `#1` để kiểm tra `OrderItemInline` hiển thị đủ từng sản phẩm, giá và số lượng.
   - Quay lại danh sách **Orders**, tick chọn cột **Paid** cho đơn `#1` rồi bấm **Save** → đăng nhập lại `minhanh_stem` mở `/orders/` thấy trạng thái đổi thành **Đã xác nhận thanh toán**.
