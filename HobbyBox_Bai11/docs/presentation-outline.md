# Dàn Ý Báo Cáo Dự Án Cuối Khóa – HobbyBox

## 1. Giới thiệu dự án
- **Tên website:** HobbyBox (*Khám phá – Sáng tạo – Học hỏi*)
- **Chủ đề:** Website bán bộ lắp ráp robot, thí nghiệm khoa học và mô hình thủ công STEM dành cho học sinh.

## 2. Các chức năng chính
1. Xem danh sách sản phẩm theo danh mục và xem chi tiết từng sản phẩm kèm sản phẩm liên quan.
2. Đăng ký, đăng nhập và đăng xuất tài khoản người dùng.
3. Giỏ hàng lưu bằng Django Session: thêm, cập nhật số lượng, xóa sản phẩm và tự tính tổng tiền VNĐ.
4. Thanh toán đặt hàng (`Order`, `OrderItem`), tự động điền thông tin người dùng đã đăng nhập và xem lịch sử đơn hàng tại `/orders/`.
5. Quản lý danh mục, sản phẩm và đơn hàng trong Django Admin.

## 3. Công nghệ sử dụng
- Python, Django 4.2.7, SQLite3, Pillow.
- HTML5, CSS3, Bootstrap 5.3.2.
- Thư viện chuẩn bị triển khai: `gunicorn`, `whitenoise`, `requirements.txt`.

## 4. Kịch bản demo trực tiếp
1. Mở trang chủ `/` và lọc thử theo danh mục.
2. Vào trang chi tiết sản phẩm, chọn số lượng và bấm **Thêm vào giỏ hàng**.
3. Cập nhật số lượng trong `/cart/`, sau đó đăng nhập/đăng ký tài khoản.
4. Chuyển sang `/order/create/`, điền thông tin giao hàng và bấm **Đặt hàng**.
5. Xem mã đơn trên trang xác nhận, mở **Lịch sử đơn hàng** (`/orders/`) và kiểm tra lại trong `/admin/`.

## 5. Khó khăn & hướng phát triển
- **Khó khăn:** Xử lý thứ tự URL động trong `store/urls.py` để tránh nhầm đường dẫn cố định với `<slug:category_slug>/`, và đảm bảo giỏ hàng trong session không lưu trực tiếp object Python.
- **Hướng phát triển:** Tích hợp thêm tìm kiếm sản phẩm, gửi email xác nhận đơn hàng và thanh toán trực tuyến thực tế.
