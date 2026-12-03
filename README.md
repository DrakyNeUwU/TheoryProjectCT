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

## Thuật toán dự báo nhu cầu của M1

M1 chạy Adjusted Weighted Moving Average (AWMA) độc lập cho từng món. Với dữ liệu mẫu, dự báo trước điều chỉnh sự kiện là 41,4 suất cơm gà và 23,1 suất mì gà. Hệ số sự kiện giả định 20% đưa hai giá trị lên 49,68 và 27,72, rồi làm tròn lên thành 50 và 28 suất.

```mermaid
flowchart TD
    A[Kiểm tra danh sách bản ghi, trạng thái sự kiện và beta] --> B{Còn bản ghi?}
    B -- Có --> C{Bán hết và có bằng chứng thiếu suất?}
    C -- Không --> D[Dùng số suất đã bán]
    C -- Có --> E{Biết số suất thiếu?}
    E -- Có --> F[Cộng số suất thiếu vào doanh số]
    E -- Không --> G[Nhân doanh số với 1 + alpha]
    D --> H[Cộng nhu cầu có trọng số và tổng trọng số]
    F --> H
    G --> H
    H --> B
    B -- Không --> I{Tổng trọng số dương?}
    I -- Không --> J[Báo lỗi dữ liệu]
    I -- Có --> K[Tính trung bình có trọng số]
    K --> L{Có sự kiện?}
    L -- Có --> M[Nhân dự báo với 1 + beta]
    L -- Không --> N[Làm tròn lên và trả nhu cầu]
    M --> N
```

```text
predict_demand(records, event, beta):
    validate records is nonempty, event is boolean, and beta is finite and nonnegative
    weighted_sum = 0
    total_weight = 0
    for each record:
        validate record
        adjusted = record.sales
        if record.sold_out and record.unmet_evidence:
            if record.unmet_demand is known:
                adjusted += record.unmet_demand
            else:
                adjusted *= 1 + record.alpha
        weighted_sum += adjusted * record.weight
        total_weight += record.weight
    if total_weight <= 0:
        raise ValueError
    demand = weighted_sum / total_weight
    if event:
        demand *= 1 + beta
    return ceiling(demand)
```

## Demo Application

Chạy từ thư mục dự án bằng Python 3.8+.

```powershell
python app.py
python app.py --switch P001 P002 P003 P004
python app.py --no-event --capacity 100
python -m unittest discover -s tests -p test_prediction.py -v
```

| Kịch bản sự kiện, công suất 65 | Nhu cầu cơm / mì | Chuẩn bị cơm / mì | Thiếu cơm / mì |
|---|---:|---:|---:|
| Chưa chọn đơn đổi | 50 / 28 | 42 / 23 | 8 / 5 |
| Mô phỏng cả bốn đơn đổi sang mì | 46 / 32 | 38 / 27 | 8 / 5 |

`--switch` áp dụng cho lần chạy hiện tại. Các đơn `confirmed` trong CSV tự động chuyển sang món thay thế. Các đơn `declined` và đơn `pending` chưa được chọn giữ món gốc.
