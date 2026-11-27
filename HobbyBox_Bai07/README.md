# HobbyBox – Bài 7: Logic giỏ hàng và Xác thực người dùng

## Đã làm gì
- Hoàn thiện lớp `Cart` (`remove`, `__iter__`, `__len__`, `get_total_price`, `clear`) và thêm `/cart/remove/<id>/`.
- Tạo `store/context_processors.py` để badge giỏ hàng trên Navbar đếm số lượng ở mọi trang.
- Kích hoạt đăng ký, đăng nhập, đăng xuất thật bằng `UserCreationForm`, `AuthenticationForm`, `authenticate`, `login`, `logout` và `messages`.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Khách có sẵn:** `minhanh_stem` / `HobbyBox@2026`.
- **Tài khoản Admin có sẵn:** `admin` / `HobbyBox@2026`.
- **Dữ liệu mẫu nếu test đăng ký mới:** Tên đăng nhập `hocsinh02`, mật khẩu `StemPassword@2026` *(tối thiểu 8 ký tự, không toàn số)*.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. **Test Đăng nhập sai/đúng & Đăng xuất:** Mở `/login/` nhập sai mật khẩu → báo lỗi đỏ; đăng nhập bằng `minhanh_stem` / `HobbyBox@2026` → chuyển về `/` với thông báo chào mừng và Navbar hiện `Chào, minhanh_stem`; bấm **Đăng xuất** → quay lại trạng thái chưa đăng nhập.
2. **Test Đăng ký mới:** Mở `/register/`, tạo tài khoản mới (ví dụ `hocsinh02` / `StemPassword@2026`) → tự đăng nhập và chuyển về `/`.
3. **Test Giỏ hàng & Badge Navbar:** Thêm 2 sản phẩm vào giỏ → kiểm tra con số trên nút **Giỏ hàng** ở Navbar tự cập nhật trên mọi trang; mở `/cart/remove/1/` để kiểm tra xóa khỏi session.
4. **Test Admin:** Vào `/admin/` bằng `admin` / `HobbyBox@2026` → kiểm tra mục **Users** có tài khoản vừa tạo và kiểm tra mục **Products**.
