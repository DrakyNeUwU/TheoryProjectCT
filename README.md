# Smart Cafeteria Meal Planning Assistant

CSC10014 – Computational Thinking, Topic 3

## Problem Definition và Use Case

Người quản lý căn tin cần quyết định số suất cơm gà và mì gà cho thứ Hai tới. Trường có sự kiện, nguyên liệu chung đủ 65 suất và bốn khách đặt cơm gà có thể đổi sang mì gà.

| Thành phần | Mô tả |
|---|---|
| Người dùng | Người quản lý căn tin |
| Đầu vào | Doanh số lịch sử, trạng thái sự kiện, công suất chung và mã đơn muốn mô phỏng đổi món |
| Luồng chính | Dự báo bằng M1, chuyển suất đặt trước theo trạng thái đơn, giữ suất cho các đơn đã biết rồi phân bổ phần còn lại |
| Đầu ra | Nhu cầu, số suất giữ cho đơn đặt trước, số suất cần chuẩn bị và số suất thiếu theo món |
| Ngoại lệ | Báo lỗi nếu mã đơn không ở trạng thái chờ hoặc công suất thấp hơn tổng số suất đã đặt |

## Decomposition, Pattern Recognition và Abstraction

- **Decomposition** — M1 đọc CSV và dự báo bằng AWMA. M2 xử lý đổi món, giải bài toán chia công suất và hiển thị kết quả.
- **Pattern Recognition** — Doanh số các thứ Hai gần đây có trọng số cao hơn. Nếu món bán hết và vẫn có khách hỏi mua, doanh số quan sát chưa phản ánh hết nhu cầu. Sự kiện trường làm tăng dự báo theo hệ số giả định.
- **Abstraction** — Mỗi đơn được biểu diễn bằng mã, món gốc, món thay thế, số suất và trạng thái. Nhu cầu M1 đã bao gồm đơn đặt trước. Khi đổi món, M2 chuyển phần đã đặt giữa hai món.

### Flowchart

```mermaid
flowchart TD
    A[Đọc dữ liệu bán và đơn đặt trước] --> B[M1 dự báo theo trạng thái sự kiện]
    B --> C[Xác định món cuối cho từng đơn]
    C --> D{Công suất đủ giữ đơn đã đặt?}
    D -- Không --> E[Báo lỗi công suất]
    D -- Có --> F[Giữ suất đặt và tính nhu cầu còn lại]
    F --> G[Chia công suất còn lại theo tỷ lệ nhu cầu]
    G --> H[In số suất chuẩn bị và số suất thiếu]
```

### Pseudocode

```text
forecast = M1.predict(sales, event)
for each known preorder:
    count its quantity against its original dish
    reserve its quantity for its final dish
if total reserved > capacity:
    report insufficient capacity
for each dish:
    unreserved demand = max(0, forecast - original booked quantity)
if remaining capacity covers total unreserved demand:
    allocate all unreserved demand
else:
    allocate floor(remaining capacity * dish demand / total unreserved demand)
    give spare portions to dishes with the largest fractional remainders
for each dish:
    prepared = reserved + allocated
    unmet = unreserved demand - allocated
```

Nếu phần dư bằng nhau, thứ tự ưu tiên là cơm gà rồi mì gà. Nếu dự báo của một món thấp hơn số suất đã đặt gốc, M2 dùng số suất đã đặt làm mức nhu cầu tối thiểu trước khi chuyển món.

## Demo Application

Chạy từ thư mục dự án bằng Python 3.8+.

```powershell
python app.py
python app.py --switch P001 P002 P003 P004
python app.py --no-event --capacity 100
python -m unittest discover -v
```

| Kịch bản sự kiện, công suất 65 | Nhu cầu cơm / mì | Chuẩn bị cơm / mì | Thiếu cơm / mì |
|---|---:|---:|---:|
| Chưa chọn đơn đổi | 50 / 28 | 42 / 23 | 8 / 5 |
| Mô phỏng cả bốn đơn đổi sang mì | 46 / 32 | 38 / 27 | 8 / 5 |

`--switch` áp dụng cho lần chạy hiện tại. Các đơn `confirmed` trong CSV tự động chuyển sang món thay thế. Các đơn `declined` và đơn `pending` chưa được chọn giữ món gốc.
