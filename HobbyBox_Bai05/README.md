# HobbyBox – Bài 5: Trang chi tiết sản phẩm – Bố cục và URL

## Đã làm gì
- Thêm URL động `<int:id>/<slug:slug>/` và `<slug:category_slug>/` trong `store/urls.py`.
- Cập nhật `product_list` lọc theo danh mục và viết `product_detail` dùng `get_object_or_404` kèm tối đa 4 sản phẩm liên quan.
- Tạo giao diện chi tiết 2 cột `store/templates/store/product/detail.html`.

## Tài khoản & dữ liệu test có sẵn
- **Tài khoản Admin:** `admin` / `HobbyBox@2026`.
- **Dữ liệu mẫu:** 3 danh mục và 11 sản phẩm trong `db.sqlite3`.

## Cách chạy và test
```powershell
py -3.10 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py test -v 2
python manage.py runserver
```
1. **Trang chủ & lọc danh mục:** Mở `http://127.0.0.1:8000/`, bấm từng mục ở Sidebar (ví dụ `/robot-va-lap-rap/`) → chỉ hiện sản phẩm cùng nhóm và mục đang chọn sáng nền xanh nhạt; bấm **Tất cả sản phẩm** để quay lại.
2. **Trang chi tiết:** Bấm vào `Robot lắp ráp MiniBot` (`/1/robot-lap-rap-minibot/`) → kiểm tra ảnh lớn, giá VNĐ, tồn kho, mô tả và khối **Sản phẩm liên quan**.
3. **Trường hợp lỗi 404:** Thử mở `/99999/khong-ton-tai/`, `/1/sai-slug/` hoặc `/danh-muc-khong-ton-tai/` → trả về 404.
4. **Admin:** Đăng nhập `/admin/` (`admin` / `HobbyBox@2026`) kiểm tra danh sách sản phẩm hoạt động bình thường.
