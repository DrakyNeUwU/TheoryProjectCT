# BÁO CÁO DỰ ÁN: SMART CAFETERIA MEAL PLANNING ASSISTANT
*(Tài liệu nháp – Mục 4 & Mục 5 dành cho Role 2 chỉnh sửa và đưa vào Google Docs / Word)*

---

## 4. Use Case Diagram (Sơ đồ Ca sử dụng)

### 4.1. Xác định tác nhân (Actors)
* **Tác nhân chính – Cafeteria Manager (Quản lý căn tin):** Người trực tiếp vận hành hệ thống mỗi sáng; thực hiện nhập thông số ngày (giới hạn nguyên liệu, sự kiện trường), kiểm tra dự đoán nhu cầu, điều chỉnh số lượng khách đổi món đặt trước và chốt kế hoạch suất ăn.
* **Tác nhân phụ – Kitchen Staff (Nhân viên bếp):** Người tiếp nhận kết quả kế hoạch suất ăn cuối cùng (số suất cơm gà và mì gà cần chuẩn bị) để tiến hành chế biến.

### 4.2. Danh sách các Use Case chính
| Mã UC | Tên Use Case | Mô tả ngắn gọn |
| :--- | :--- | :--- |
| **UC1** | Input Daily Parameters | Nhập giới hạn nguyên liệu tối đa (`65` suất), dữ liệu bán hàng ngày tương đương và đánh dấu có sự kiện trường hay không. |
| **UC2** | Forecast Meal Demand | Phân tích dữ liệu lịch sử (bao gồm xử lý trường hợp bán hết sớm lúc `11:45` với `40` suất cơm gà) và tính nhu cầu dự kiến khi có sự kiện. |
| **UC3** | Manage Preorder Changes | Quản lý đơn đặt trước cố định và mô phỏng kịch bản `0–4` khách chuyển từ cơm gà sang mì gà. |
| **UC4** | Allocate Meal Portions | Phân bổ số lượng suất cơm gà và mì gà sao cho tổng không vượt quá `65` suất, đồng thời hạn chế bán hết sớm và dư thừa. |
| **UC5** | View Recommended Plan & Charts | Hiển thị bảng số lượng đề xuất, trạng thái sử dụng nguyên liệu (`65/65`), cảnh báo vượt sức chứa và biểu đồ so sánh. |
| **UC6** | Confirm & Send Plan to Kitchen | Quản lý xác nhận kế hoạch cuối cùng và chuyển thông tin cho nhân viên bếp thực hiện. |

### 4.3. Sơ đồ Use Case (Minh họa luồng tương tác)
*(Gợi ý: Khi đưa vào Google Docs/Word, bạn có thể vẽ lại bằng Draw.io theo cấu trúc dưới đây với hình người cho Actor và hình oval cho Use Case)*

```mermaid
flowchart LR
    Manager(["Cafeteria Manager<br/>(Primary Actor)"])
    Kitchen(["Kitchen Staff<br/>(Secondary Actor)"])

    subgraph System["Smart Cafeteria Meal Planning Assistant"]
        UC1(("UC1: Input Daily<br/>Parameters"))
        UC2(("UC2: Forecast<br/>Meal Demand"))
        UC3(("UC3: Manage Preorder<br/>Changes"))
        UC4(("UC4: Allocate Meal<br/>Portions"))
        UC5(("UC5: View Recommended<br/>Plan & Charts"))
        UC6(("UC6: Confirm & Send<br/>Plan to Kitchen"))
    end

    Manager --> UC1
    Manager --> UC3
    Manager --> UC5
    Manager --> UC6
    UC1 -.->|includes| UC2
    UC2 --> UC4
    UC3 --> UC4
    UC4 --> UC5
    UC6 --> Kitchen
```

### 4.4. Đặc tả Use Case chính: Lập kế hoạch suất ăn hằng ngày
* **Use Case:** Lập kế hoạch suất ăn hằng ngày (`UC1` $\to$ `UC6`)
* **Tác nhân:** Cafeteria Manager (chính), Kitchen Staff (phụ)
* **Điều kiện tiên quyết (Preconditions):** Hệ thống đã có dữ liệu bán hàng các ngày tương đương (`sales.csv`), danh sách đơn đặt trước (`preorders.csv`) và biết tổng giới hạn nguyên liệu trong ngày (`65` suất).
* **Luồng sự kiện chính (Main Flow):**
  1. Quản lý mở ứng dụng và nhập/kiểm tra thông số ngày: tổng giới hạn `65` suất, trạng thái **School Event** (Thứ Hai tới có sự kiện).
  2. Hệ thống nạp dữ liệu thứ Hai tuần trước (`40` suất cơm gà bán hết lúc `11:45`) và cộng phần bù nhu cầu chưa được đáp ứng.
  3. Quản lý điều chỉnh số khách đặt trước có khả năng đổi từ cơm gà sang mì gà (trong nhóm `4` khách linh hoạt).
  4. Hệ thống chạy thuật toán phân bổ để chia `65` suất cho 2 món sao cho cân bằng giữa rủi ro hết hàng sớm và lượng thức ăn dư thừa.
  5. Hệ thống hiển thị kế hoạch đề xuất, biểu đồ so sánh nhu cầu vs. số suất phân bổ và cảnh báo nếu tổng nhu cầu vượt `65`.
  6. Quản lý chốt số lượng và gửi cho nhân viên bếp.
* **Hậu điều kiện (Postconditions):** Nhân viên bếp nhận được số lượng suất cơm gà và mì gà cụ thể với tổng $\le 65$ suất.

---

## 5. Decomposition (Phân rã vấn đề)

### 5.1. Mục đích của Decomposition
Bài toán *"lập kế hoạch suất ăn cho căn tin khi có giới hạn nguyên liệu và biến động nhu cầu"* là bài toán tổng hợp gồm nhiều yếu tố đan xen (dữ liệu lịch sử bị thiếu do hết hàng sớm, tác động của sự kiện trường, khách đổi món đặt trước, và giới hạn `65` suất). Bằng phương pháp **Decomposition (Phân rã)** trong Tư duy Tính toán, bài toán lớn được chia nhỏ thành **4 module độc lập**, giúp dễ thiết kế thuật toán, dễ phân chia cho 2 thành viên (M1 & M2) và dễ kiểm thử từng phần trước khi ghép nối.

### 5.2. Cấu trúc phân rã hệ thống

```mermaid
flowchart TD
    Root["Smart Cafeteria Meal Planning Assistant<br/>(Lập kế hoạch suất ăn tối ưu <= 65 suất)"]
    
    M1["1. Data Processing &<br/>Demand Forecasting (M1)"]
    M2["2. Preorder & Switch<br/>Management (M2)"]
    M3["3. Constrained Meal<br/>Allocation (M2)"]
    M4["4. UI & Visualization<br/>Dashboard (M2)"]

    Root --> M1
    Root --> M2
    Root --> M3
    Root --> M4

    M1 --> M1a["Đọc sales.csv & preorders.csv"]
    M1 --> M1b["Bù trừ nhu cầu khi hết hàng lúc 11:45"]
    M1 --> M1c["Tính hệ số tăng do sự kiện trường"]

    M2 --> M2a["Tách đơn cố định vs. 4 đơn linh hoạt"]
    M2 --> M2b["Tính lượng dịch chuyển cơm -> mì"]

    M3 --> M3a["Kiểm tra ràng buộc tổng <= 65 suất"]
    M3 --> M3b["Phân bổ cân bằng tránh hết sớm & dư thừa"]
    M3 --> M3c["Tạo cảnh báo vượt sức chứa"]

    M4 --> M4a["Nhập liệu & thanh kéo đổi món (Streamlit)"]
    M4 --> M4b["Hiển thị bảng kết quả & biểu đồ"]
```

### 5.3. Chi tiết các thành phần sau khi phân rã

| STT | Thành phần (Sub-problem) | Nhiệm vụ cụ thể | File phụ trách | Thành viên |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Data Processing & Demand Forecasting** | Đọc dữ liệu bán hàng và đặt trước; nhận diện việc `40` suất cơm gà bán hết lúc `11:45` để ước lượng nhu cầu thực; áp dụng mức tăng cho ngày có sự kiện trường. | `data_processing.py`<br/>`demand_prediction.py` | **M1** |
| **2** | **Preorder Management** | Phân tách đơn đặt trước cố định và `4` đơn đặt cơm gà có thể đổi sang mì gà; tính số lượng điều chỉnh cho từng món theo kịch bản đổi món (`0–4` khách). | `preorder_management.py` | **M2** |
| **3** | **Meal Allocation** | Kết hợp nhu cầu dự đoán và biến động đặt trước; phân bổ số suất cơm gà ($R$) và mì gà ($N$) sao cho $R + N \le 65$; ưu tiên đơn cố định và xuất cảnh báo nếu nhu cầu vượt sức chứa. | `meal_planning.py` | **M2** |
| **4** | **UI & Visualization** | Xây dựng giao diện web tương tác bằng Streamlit; nhận đầu vào từ quản lý; hiển thị kết quả đề xuất, tỷ lệ `65/65` và biểu đồ so sánh trực quan. | `app.py` | **M2** |

### 5.4. Lợi ích của cách phân rã này
* **Tách biệt dữ liệu và giao diện:** Khi thuật toán dự đoán (M1) thay đổi cách tính nhu cầu bù trừ, phần phân bổ và giao diện (M2) không bị ảnh hưởng miễn là giữ đúng cấu trúc dữ liệu đầu vào/đầu ra.
* **Kiểm thử độc lập:** Từng module có thể viết unit test riêng (`test_prediction.py` và `test_planning.py`) để đảm bảo tính đúng đắn trước khi tích hợp toàn hệ thống.
