# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `["KH01","KH02","KH01"], 2` | `["KH01"]` | `[]` | Sai ngưỡng | `["KH01"] / ["KH01"]` |
| 2 | `["kh03 ","KH03","KH03"], 2` | `["KH03"]` | `[]` | Sai chuẩn hóa | `["KH03"] / ["KH03"]` |
| 3 | `["KH09","KH02","KH09","KH02"], 2` | `["KH02","KH09"]` | `["KH09","KH02"]` | Sai thứ tự | `["KH02","KH09"] / ["KH02","KH09"]` |
| 4 | `["KH01","KH02"], 2` | `[]` | `[]` | Đúng | `[] / []` |
| 5 | `[], 2` | `[]` | `[]` | Đúng | `[] / []` |
| 6 | `["KH01"] * 50000, 50000` | `["KH01"]` | Chậm | Sai hiệu năng | đúng / đúng nhanh |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1 | `buyers.count(b) > min_orders` | Dùng `>` thay vì `>=`, bỏ khách có đúng ngưỡng |
| 2 | Bộ 2 | `buyers.count(b)` | Không chuẩn hóa chữ hoa và khoảng trắng |
| 3 | Bộ 3 | `append(b)` | Kết quả theo thứ tự gặp thay vì thứ tự mã |
| 4 | Bộ 6 | `count()` và `in result` trong vòng lặp | Mỗi lần quét toàn bộ hoặc một phần lớn danh sách |

### Chạy tay lỗi 1
`["KH01","KH02","KH01"]`, min=2. `KH01` có count=2, nhưng `2 > 2` sai nên KH01 không được thêm.

### Chạy tay lỗi 2
`"kh03 "` và `"KH03"` là cùng khách sau strip/upper; mã gốc không chuẩn hóa nên count tách thành hai nhóm.

### Chạy tay lỗi 3
KH09 xuất hiện trước KH02 nên mã AI trả `["KH09","KH02"]`; cần sorted kết quả để ra `["KH02","KH09"]`.

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của `count()` với n đơn của n khách khác nhau: n lần gọi, mỗi lần quét n phần tử -> O(n²).

Số lần so sánh của `in result`: trường hợp n khách khác nhau có thể quét đến n phần tử cho mỗi vòng -> O(n²).

Big-O thời gian: O(n²); bộ nhớ phụ: O(n) trong bản đã sửa do danh sách chuẩn hóa và kết quả.

Thời gian đo với 50.000 đơn: đo bằng `time.perf_counter()` cho hàm 1 và hàm 2 trên cùng một máy.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Giữ ở hàm đánh giá | Dễ giữ cách đếm bằng `count()` |
| `buyers.count(b) > min_orders` | Sửa thành normalized.count(b) >= min_orders | Chuẩn hóa và đúng ngưỡng |
| `b not in result` và `append` | Giữ kiểm tra trùng | Tránh thêm một khách nhiều lần |
| Giá trị trả về `result` | Sửa thành `sorted(result)` | Đảm bảo xếp tăng dần |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Thực tế không đúng do count/in quét list |

## 5. Giải pháp thứ hai

Ý tưởng:
Chuẩn hóa mã, sắp xếp danh sách rồi đếm từng nhóm liên tiếp. Không dùng `set`, `dict` hay `collections`.

Mã giả:
```
normalized = [buyer.strip().upper() cho buyer trong buyers]
normalized.sort()
i = 0
trong khi i < len(normalized):
    code = normalized[i]
    j = i + 1
    trong khi j < len(normalized) và normalized[j] == code:
        j += 1
    nếu j - i >= min_orders:
        result.append(code)
    i = j
trả result
```

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | Chạy chậm hơn | Chạy nhanh hơn |
| Dễ đọc | Cao | Cao |
| Phù hợp với 100 đơn / 50.000 đơn | Tốt với 100 đơn, kém với 50.000 | Phù hợp cả hai |

Giải pháp chọn cho báo cáo quý và lý do:
Chọn `loyal_customers_fast` vì sorting và duyệt nhóm phù hợp dữ liệu lớn, đồng thời không dùng `set`, `dict` hay `collections`.
