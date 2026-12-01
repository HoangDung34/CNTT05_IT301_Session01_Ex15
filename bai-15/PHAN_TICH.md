# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

|Bộ| Dữ liệu (buyers, min_orders)                          | Kết quả đúng      | Kết quả của mã AI         | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2)          |
|--|-------------------------------------------------------|-------------------|---------------------------|------------|--------------------------------------|
|1 |(["KH01", "KH02", "KH01"], 2)                          | ["KH01"]          | []                        | Sai        | ["KH01"] / ["KH01"]                  |
|2 |(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2)| ["KH01", "KH03"]  | []                        | Sai        | ["KH01", "KH03"] / ["KH01", "KH03"]  |
|3 |(["KH09", "KH02", "KH09", "KH02"], 2)                  | ["KH02", "KH09"]  | ["KH09", "KH02"]          | Sai        | ["KH02", "KH09"] / ["KH02", "KH09"]  |
|4 |(["KH01", "KH01", "KH02"], 1)                          | ["KH01", "KH02"]  | ["KH01"]                  | Sai        | ["KH01", "KH02"] / ["KH01", "KH02"]  |
|5 |(["KH02", "KH01", "kh01 "], 2)                         | ["KH01"]          | []                        | Sai        | ["KH01"] / ["KH01"]                  |
|6 |([], 1)                                                | []                | []                        | Đúng       | [] / []                              |

## 2. Các lỗi tìm được

|Lỗi| Bộ dữ liệu làm lộ lỗi                                  | Dòng lệnh gây lỗi             | Nguyên nhân                                                      |
|---|--------------------------------------------------------|-------------------------------|------------------------------------------------------------------|
|1  |(["KH01", "KH02", "KH01"], 2)                           |if buyers.count(b) > min_orders| Dùng > thay vì >=, bỏ sót khách có đúng min_orders đơn           |
|2  |(["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2) |if buyers.count(b) > min_orders| Không chuẩn hóa strip().upper(), đếm sót "kh03 " và " kh01"      |
|3  |(["KH09", "KH02", "KH09", "KH02"], 2)                   |return result                  | Trả về theo thứ tự xuất hiện đầu tiên, không sắp xếp tăng dần.   |

### Chạy tay lỗi 1
Bộ nhỏ nhất: `buyers = ["KH01", "KH01"]`, `min_orders = 2`.

| Lượt | i | b      | count(b) | Điều kiện (`> 2`) | result | Ghi chú                      |
|------|---|--------|----------|-------------------|--------|------------------------------|
| 1    | 0 | "KH01" | 2        | False             | []     | 2 > 2 sai, không thêm "KH01" |
| 2    | 1 | "KH01" | 2        | False             | []     | 2 > 2 sai, không thêm "KH01" |

### Chạy tay lỗi 2
Bộ nhỏ nhất: `buyers = ["kh01", "KH01"]`, `min_orders = 2`.

| Lượt | i | b      | count(b) | Điều kiện (`> 2`) | result | Ghi chú                                 |
|------|---|--------|----------|-------------------|--------|-----------------------------------------|
| 1    | 0 | "kh01" | 1        | False             | []     | Không gộp với "KH01", đếm chỉ ra 1      |
| 2    | 1 | "KH01" | 1        | False             | []     | Không gộp với "kh01", đếm chỉ ra 1      |

### Chạy tay lỗi 3
Bộ nhỏ nhất: `buyers = ["KH02", "KH01", "KH02", "KH01"]`, `min_orders = 2`.

| Lượt | i | b      | count(b) | Điều kiện (`> 2`) | result           | Ghi chú                                 |
|------|---|--------|----------|-------------------|------------------|-----------------------------------------|
| 1    | 0 | "KH02" | 2        | False             | []               | Lỗi `>` nên chưa thêm "KH02"            |
| 2    | 1 | "KH01" | 2        | False             | []               | Giả sử `>=`: thêm "KH02" rồi "KH01"     |
| 3    | 2 | "KH02" | 2        | False             | ["KH02"]         | Đã có trong result                      |
| 4    | 3 | "KH01" | 2        | False             | ["KH02", "KH01"] | Sai thứ tự (đúng phải là ["KH01", "KH02"]) |

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: n times n = n^2 lần

Số lần so sánh của in result: tối đa 0 + 1 + 2 + dots + (n - 1) = frac{n(n-1)}{2} lần.

Big-O thời gian: O(n^2) ; bộ nhớ phụ: O(k) với k là số khách thân thiết (tệ nhất O(n))

Thời gian đo với 50.000 đơn: ~23 giây (Python 3.14, máy cá nhân)

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI                    | Quyết định (giữ / sửa / loại bỏ) | Lý do                                                                 |
|-----------------------------------------|----------------------------------|-----------------------------------------------------------------------|
| Vòng lặp `for b in buyers`              | Sửa                              | Chuẩn hóa mã khách `b.strip().upper()` trước khi xử lý.               |
| `buyers.count(b) > min_orders`          | Sửa                              | Đổi thành `>= min_orders` và đếm trên list mã đã chuẩn hóa.           |
| `b not in result` và `append`           | Giữ                              | Tránh trùng lặp mã khách vào danh sách kết quả.                       |
| Giá trị trả về `result`                 | Sửa                              | Trả về `sorted(result)` để xếp tăng dần theo mã.                      |
| Lời giải thích "O(n), bộ nhớ phụ O(1)"  | Loại bỏ                          | Sai: thời gian thực tế là $O(n^2)$ do `count()` và `in` lồng lặp      |

## 5. Giải pháp thứ hai

Ý tưởng: Tạo list mới đã chuẩn hóa (`strip().upper()`) rồi `sorted()` để các mã giống nhau nằm cạnh nhau và sẵn thứ tự tăng dần, sau đó đếm liên tiếp một lượt để lọc khách có số đơn `>= min_orders` (không sửa list gốc, không dùng `set`/`dict`/`collections`).

Mã giả:
```text
items = sorted([x.strip().upper() for x in buyers])
result = []
nếu items rỗng: trả về []
cur = items[0], cnt = 1
với từng x từ items[1:]:
    nếu x == cur: cnt += 1
    ngược lại:
        nếu cnt >= min_orders: thêm cur vào result
        cur = x, cnt = 1
nếu cnt >= min_orders: thêm cur vào result
trả về result