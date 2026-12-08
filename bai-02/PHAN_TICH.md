# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chọn menu | Chuỗi `"1"` đến `"5"` (`str`) | Chạy chức năng tương ứng | Nhập ngoài 1–5 hoặc nhập chữ (`"x"`, rỗng): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| 1. Xem sơ đồ ghế | Không nhập thêm | In sơ đồ ghế + dòng màn hình và `Còn trống <a>/<n> ghế` | Các hàng phải là list riêng (đặt ghế hàng A không làm đổi hàng khác) |
| 2. Đặt ghế | Tên ghế như `"C5"`, `"a5"` (`str`) | `Đã đặt ghế <GHẾ>.` | Sai dạng (`"5B"`, `"CC5"`, `"C-1"`, rỗng): `Lỗi: Ghế không hợp lệ`<br>Ngoài phòng (`"F1"`, `"A11"`, `"A0"`): `Lỗi: Ghế ngoài phòng chiếu`<br>Ghế đã có người đặt: `Lỗi: Ghế <GHẾ> đã có người đặt` |
| 3. Hủy ghế | Tên ghế như `"C6"`, `"c6"` (`str`) | `Đã hủy ghế <GHẾ>.` | Sai dạng: `Lỗi: Ghế không hợp lệ`<br>Ngoài phòng: `Lỗi: Ghế ngoài phòng chiếu`<br>Ghế đang trống: `Lỗi: Ghế <GHẾ> chưa được đặt` |
| 4. Tìm ghế ngồi cùng nhau | Số người `k` từ 1 đến 10 (`str` đổi sang `int`) | Đủ ghế: `Gợi ý: <ghế đầu> đến <ghế cuối>`<br>Không đủ ghế: `Không còn đủ ghế liền nhau.` | Nhập không phải số nguyên hoặc ngoài 1–10 (`"0"`, `"11"`, `"abc"`, rỗng): `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| 5. Thoát | Không nhập thêm | `Chúc quý khách xem phim vui vẻ!` rồi thoát chương trình | Không có |

## 2. Luồng chương trình

1. Khởi tạo phòng chiếu mẫu `hall = make_sample_hall()` (5 hàng × 10 ghế, đã đặt sẵn 6 ghế `A3, A4, C5, C6, C7, E1`).
2. Vào vòng lặp `while True`:
   - Gọi `show_menu()` để in menu 5 chức năng.
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: in `render(hall)`, gọi `free_count(hall)` và in `Còn trống <trống>/<tổng> ghế`.
   - Nếu `choice == "2"`: nhập tên ghế, gọi `book(hall, seat_input)` trong khối `try ... except ValueError`: hợp lệ thì in `Đã đặt ghế <GHẾ>.`, có lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: nhập tên ghế, gọi `cancel(hall, seat_input)` trong khối `try ... except ValueError`: hợp lệ thì in `Đã hủy ghế <GHẾ>.`, có lỗi thì in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: nhập số người, chuyển sang `int` và kiểm tra `1 <= k <= 10`. Nếu sai thì in `Lỗi: Số người phải là số nguyên từ 1 đến 10`. Nếu đúng thì gọi `find_block(hall, k)`: có kết quả thì in `Gợi ý: <đầu> đến <cuối>`, trả `None` thì in `Không còn đủ ghế liền nhau.`.
   - Nếu `choice == "5"`: in `Chúc quý khách xem phim vui vẻ!` và `break` để kết thúc.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

- Cách sai: `hall_sai = [["."] * 3] * 2`

Phép `* 2` chỉ sao chép tham chiếu đến cùng một list con, nên cả hai hàng đều trỏ chung một đối tượng trong bộ nhớ:

```text
hall_sai
  |-- [0] --+
  |         v
  +-- [1] --> [".", ".", "."]   (dùng chung 1 list)
```

Khi sửa `hall_sai[0][1] = "X"`, thì `hall_sai[1][1]` cũng tự đổi thành `"X"`.
Kiểm chứng bằng `is`: `hall_sai[0] is hall_sai[1]` trả về `True`.

- Cách đúng trong `make_hall(2, 3)` (dùng vòng lặp `for`, mỗi lượt tạo một list mới `["."] * cols`):

```text
hall_dung
  |-- [0] --> [".", ".", "."]   (list riêng của hàng A)
  +-- [1] --> [".", ".", "."]   (list riêng của hàng B)
```

Khi sửa `hall_dung[0][1] = "X"`, chỉ hàng A thay đổi, hàng B vẫn toàn `"."`.
Kiểm chứng bằng `is`: `hall_dung[0] is hall_dung[1]` trả về `False` (tức `hall_dung[0] is not hall_dung[1]` là `True`).

## 4. Công thức chỉ số và Big-O

Công thức đổi tên ghế `"C5"` thành chỉ số `(row_index, col_index)` tính từ 0:

- Bỏ khoảng trắng hai đầu và đổi sang chữ hoa -> `"C5"` (chữ cái hàng `'C'`, phần số `"5"`).
- Chỉ số hàng: `row_index = ord(row_char) - ord("A")` -> với `'C'`: `ord("C") - ord("A") = 67 - 65 = 2`.
- Chỉ số ghế: `col_index = int(seat_part) - 1` -> với `"5"`: `5 - 1 = 4`.
- Vậy `"C5"` nằm tại `hall[2][4]`. Đổi ngược lại sang tên ghế chuẩn: `chr(65 + row_index)` ghép với `col_index + 1`.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (`book`) | `O(1)` | Sau khi đổi tên ghế sang `(row_index, col_index)`, chỉ truy cập và gán trực tiếp 1 phần tử `hall[row_index][col_index]`. |
| Đếm ghế trống (`free_count`) | `O(R * C)` | Duyệt qua toàn bộ `R` hàng, mỗi hàng `C` ghế để kiểm tra và đếm các ô `"."`. |
| Tìm khối ghế (`find_block`) | `O(R * C)` | Duyệt từng hàng từ A trở xuống, mỗi hàng đi đúng một lượt từ trái sang phải đếm số ghế trống liền nhau (gặp `"X"` đặt lại về 0); trường hợp xấu nhất xét hết `R * C` ghế. |
