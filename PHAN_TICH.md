# PHÂN TÍCH — Galaxy Ticket Report CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem từng ngày | Không cần input | In số vé của từng ngày và `Có n ngày` | Không có |
| 2. Tổng trong khoảng | Hai ngày `a`, `b` | `Ngày a đến b: tổng vé` | Ngày không phải số nguyên hoặc ngoài `[1, n]`: `Lỗi: Ngày phải là số nguyên từ 1 đến n`; `a > b`: `Lỗi: Khoảng ngày không hợp lệ: a - b` |
| 3. Trung bình | Hai ngày `a`, `b` | Trung bình, làm tròn hiển thị 1 chữ số thập phân | Cùng quy tắc kiểm tra như chức năng 2 |
| 4. Thêm ngày | Số vé nguyên từ 0 đến 100000 | Thêm vào dữ liệu, in số ngày mới và số vé | Sai kiểu hoặc ngoài giới hạn: `Lỗi: Số vé phải là số nguyên từ 0 đến 100000`; không thay đổi dữ liệu |
| 5. Thoát | Không cần input | In tổng vé và số ngày, kết thúc | Không có |

Menu không hợp lệ được báo lỗi và chương trình tiếp tục. Sau mỗi thao tác chưa thoát, menu được hiển thị lại. Số vé `0` là hợp lệ.

## 2. Mảng cộng dồn

Dữ liệu mẫu:

` sales = [120, 95, 80, 150, 210, 340, 310, 130, 90, 85, 160, 230, 360, 330] `

Mảng cộng dồn có thêm ô 0 ở đầu:

| Chỉ số | Ý nghĩa | Giá trị prefix |
|---:|---|---:|
| 0 | Chưa có ngày nào | 0 |
| 1 | Tổng ngày 1 | 120 |
| 2 | Tổng ngày 1–2 | 215 |
| 3 | Tổng ngày 1–3 | 295 |
| 4 | Tổng ngày 1–4 | 445 |
| 5 | Tổng ngày 1–5 | 655 |
| 6 | Tổng ngày 1–6 | 995 |
| 7 | Tổng ngày 1–7 | 1305 |
| 8 | Tổng ngày 1–8 | 1435 |
| 9 | Tổng ngày 1–9 | 1525 |
| 10 | Tổng ngày 1–10 | 1610 |
| 11 | Tổng ngày 1–11 | 1770 |
| 12 | Tổng ngày 1–12 | 2000 |
| 13 | Tổng ngày 1–13 | 2360 |
| 14 | Tổng ngày 1–14 | 2690 |

Với ngày bắt đầu `a` và ngày kết thúc `b` (tính cả hai đầu):

` tổng(a, b) = prefix[b] - prefix[a - 1] `

Dùng `a - 1` vì `prefix[b]` chứa toàn bộ vé từ ngày 1 đến ngày b; cần bỏ phần từ ngày 1 đến ngày trước a. Nếu trừ `prefix[a]`, ta sẽ bỏ luôn vé của ngày a.

- Ngày 5 đến 7: `prefix[7] - prefix[4] = 1305 - 445 = 860` vé (210 + 340 + 310).
- Ngày 7 đến 7: `prefix[7] - prefix[6] = 1305 - 995 = 310` vé.

## 3. Thêm ngày và sửa ngày cũ

Khi thêm một ngày có `x` vé, tổng mới chỉ là tổng cũ cộng x. Vì vậy chỉ cần `prefix.append(prefix[-1] + x)` — một lần append, không cần dựng lại các ô trước đó. Đồng thời thêm x vào danh sách doanh số gốc.

Nếu sửa số vé của một ngày cũ, các tổng cộng dồn từ ngày đó trở đi đều thay đổi. Cách đơn giản là cập nhật lại toàn bộ phần prefix phía sau ngày được sửa (hoặc dựng lại mảng cộng dồn). Khác với thêm cuối danh sách, sửa ngày giữa không thể chỉ cập nhật một ô.

## 4. Độ phức tạp và số phép cộng

- Dựng prefix cho n ngày: O(n), thực hiện n phép cộng.
- Một câu hỏi tổng/trung bình: O(1), một phép trừ để lấy tổng; trung bình thêm một phép chia.
- Thêm ngày cuối: O(1) thời gian khấu hao, một phép cộng và một lần append vào prefix (cùng một lần append vào danh sách dữ liệu).

Bản cũ cộng từng ngày cho mỗi truy vấn. Với 300.000 ngày và 200.000 truy vấn, trường hợp xấu nhất là:

`200.000 × (300.000 - 1) = 59.999.800.000` phép cộng.

Bản mới dựng prefix một lần: 299.999 phép cộng để tạo prefix, sau đó 200.000 truy vấn chỉ cần 200.000 phép trừ. Tổng xấp xỉ 499.999 phép toán số học chính (chưa tính kiểm tra và định dạng), thay vì gần 60 tỷ phép cộng. Đây là khác biệt giữa O(n) mỗi truy vấn và O(1) mỗi truy vấn.

## 5. Luồng chương trình (mã giả)

1. Gọi `make_sales()` lấy dữ liệu ban đầu.
2. Gọi `build_prefix(sales)` đúng một lần.
3. Hiển thị menu và đọc lựa chọn:
   - `1`: duyệt danh sách doanh số, in từng ngày.
   - `2` hoặc `3`: đọc a, b; kiểm tra kiểu số nguyên, giới hạn ngày và thứ tự; nếu hợp lệ thì truy vấn prefix.
   - `4`: đọc số vé; kiểm tra miền 0..100000; hợp lệ thì append vào sales và prefix.
   - `5`: in tổng `prefix[-1]` và số ngày rồi kết thúc.
   - lựa chọn khác: in lỗi, tiếp tục vòng lặp.
4. Sau thao tác chưa thoát, hiển thị lại menu.
