# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem suất chiếu | Lựa chọn (str) | Danh sách đã sắp xếp, số lượt chạy | Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2. |
| Thêm suất | Mã (str), tên phim (str), giờ (str), ghế (int) | Đã thêm suất S6 | Mã suất trống hoặc đã có; tên phim không được để trống; giờ không hợp lệ; số ghế không hợp lệ |
| Đặt vé | Mã suất (str), số vé (int) | Cập nhật số ghế còn lại | Số vé phải từ 1 đến 10; suất không đủ ghế; không có suất |
| Thoát | Lựa chọn 4 (str) | Kết thúc chương trình | Không có |

## 2. Luồng chương trình (cả menu phụ)
Menu chính:
- Khởi tạo danh sách bằng make_shows()
- Hiển thị menu và nhận lựa chọn.
- Nếu chọn 1: chuyển đến menu phụ xem suất chiếu.
- Nếu chọn 2: nhập và kiểm tra thông tin, thêm suất nếu hợp lệ.
- Nếu chọn 3: nhập mã suất và số vé, kiểm tra rồi cập nhật ghế.
- Nếu chọn 4: kết thúc chương trình.
- Nếu lựa chọn sai: thông báo lỗi và quay lại menu.

Menu phụ
- Hiển thị hai cách xếp: theo giờ hoặc theo ghế.
- Nhận lựa chọn.
- Tạo bản sao danh sách gốc.
- Gọi Bubble Sort với hàm so sánh tương ứng.
- In danh sách và số lượt đã chạy.
- Quay lại menu chính.
## 3. Hàm so sánh cho hai cách xếp
Theo giờ chiếu:
- Giờ nhỏ hơn đứng trước.
- Nếu cùng giờ, mã suất nhỏ hơn đứng trước.

Theo ghế trống:
- Số ghế lớn hơn đứng trước.
- Nếu cùng số ghế, mã suất nhỏ hơn đứng trước.
## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay
Giải thuật:
1. Khởi tạo biến đếm số lượt bằng 0.
2. Bắt đầu mỗi lượt, đặt swapped = False.
3. Duyệt các cặp phần tử kề nhau.
4. Nếu sai thứ tự thì đổi chỗ bằng biến temp, đặt swapped = True.
5. Kết thúc lượt, tăng biến đếm lên 1.
6. Nếu swapped = False thì dừng, ngược lại tiếp tục.