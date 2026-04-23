# 📊 Inventory Tracker - Real-time

Tool theo dõi và dự báo tồn kho tự động từ Excel với khả năng cập nhật real-time.

## ✨ Tính năng

- ✅ **Real-time monitoring**: Tự động cập nhật khi bạn chỉnh sửa Excel
- ✅ **Tính toán lũy kế**: Tính tồn kho cumulative theo thời gian
- ✅ **Multi-source data**: Xử lý dữ liệu từ Onhand, Coming, Sales
- ✅ **Future forecasting**: Dự báo tồn kho tương lai dựa trên lịch nhập/xuất
- ✅ **Auto-save results**: Kết quả tự động ghi vào sheet RESULT

## 📋 Yêu cầu hệ thống

- Python 3.8 trở lên
- Microsoft Excel hoặc LibreOffice Calc
- Windows/Mac/Linux

## 🚀 Cài đặt

### Bước 1: Clone hoặc download project

```bash
cd inventory-tracker
```

### Bước 2: Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### Bước 3: Tạo file Excel mẫu (optional)

```bash
python create_template.py
```

File mẫu sẽ được tạo tại: `data/inventory_template.xlsx`

## 📊 Cấu trúc dữ liệu Excel

File Excel cần có **3 sheets** với cấu trúc sau:

### Sheet 1: Onhand (Tồn kho hiện tại)

| SKU    | Qty |
|--------|-----|
| SKU001 | 100 |
| SKU002 | 50  |

### Sheet 2: Coming (Hàng sắp về)

| SKU    | Qty | ETA Date   |
|--------|-----|------------|
| SKU001 | 50  | 2026-04-25 |
| SKU002 | 100 | 2026-04-27 |

### Sheet 3: Sales (Đơn hàng)

| SKU    | Qty | Delivery Date |
|--------|-----|---------------|
| SKU001 | 30  | 2026-04-24    |
| SKU002 | 20  | 2026-04-26    |

### Sheet 4: RESULT (Tự động tạo)

| Date       | SKU    | Qty | Available Stock |
|------------|--------|-----|-----------------|
| 2026-04-23 | SKU001 | 100 | 100             |
| 2026-04-24 | SKU001 | -30 | 70              |
| 2026-04-25 | SKU001 | 50  | 120             |

## 🎯 Cách sử dụng

### Mode 1: Real-time monitoring (Khuyên dùng)

Tool sẽ tự động theo dõi file và cập nhật khi bạn chỉnh sửa:

```bash
cd src
python main.py --file ../data/inventory_template.xlsx
```

Sau đó:
1. Mở file Excel
2. Chỉnh sửa dữ liệu trong sheet Onhand, Coming, hoặc Sales
3. Lưu file (Ctrl+S)
4. Tool tự động tính toán và cập nhật sheet RESULT

**Để dừng tool**: Nhấn `Ctrl+C`

### Mode 2: Run once (Chạy 1 lần)

Chỉ chạy tính toán 1 lần rồi thoát:

```bash
cd src
python main.py --file ../data/inventory_template.xlsx --once
```

## 🔧 Cấu hình

Bạn có thể tùy chỉnh cấu hình trong file `src/config.py`:

```python
# Tên các sheets
SHEET_ONHAND = "Onhand"
SHEET_COMING = "Coming"
SHEET_SALES = "Sales"
SHEET_RESULT = "RESULT"

# Tên các cột
ONHAND_COLS = {'sku': 'SKU', 'qty': 'Qty'}
COMING_COLS = {'sku': 'SKU', 'qty': 'Qty', 'eta_date': 'ETA Date'}
SALES_COLS = {'sku': 'SKU', 'qty': 'Qty', 'delivery_date': 'Delivery Date'}

# File watcher settings
DEBOUNCE_DELAY = 2  # Đợi 2 giây sau khi lưu file mới tính toán
```

## 📈 Logic tính toán

### Công thức

```
Available Stock[date][sku] = 
  Onhand[sku] 
  + SUM(Coming[sku] where ETA Date <= date)
  - SUM(Sales[sku] where Delivery Date <= date)
```

### Ví dụ

**Dữ liệu đầu vào:**
- Onhand: SKU001 = 100 (ngày 23/04)
- Coming: SKU001 = 50 (ETA: 25/04)
- Sales: SKU001 = 30 (Delivery: 24/04)

**Kết quả:**
- 23/04: 100 (tồn ban đầu)
- 24/04: 70 (100 - 30 sales)
- 25/04: 120 (70 + 50 coming)

## 🐛 Xử lý lỗi

### Lỗi: "Required sheet not found"
- **Nguyên nhân**: Thiếu sheet Onhand, Coming, hoặc Sales
- **Giải pháp**: Đảm bảo file Excel có đủ 3 sheets với tên chính xác

### Lỗi: "Missing required columns"
- **Nguyên nhân**: Thiếu cột SKU, Qty, hoặc Date
- **Giải pháp**: Kiểm tra tên cột trong file Excel khớp với config

### Tool không tự động cập nhật
- **Nguyên nhân**: File đang mở bởi nhiều chương trình
- **Giải pháp**: Đóng các chương trình khác đang mở file Excel

## 📝 Logs

Logs được lưu tại: `logs/inventory_tracker.log`

Để xem logs real-time:

```bash
tail -f logs/inventory_tracker.log
```

## 🎨 Mở rộng tương lai

- [ ] Dashboard web với charts
- [ ] Dự báo bằng Machine Learning (ARIMA, Prophet)
- [ ] Cảnh báo tồn kho thấp/cao qua email
- [ ] Export báo cáo PDF
- [ ] Integration với ERP systems
- [ ] Multi-warehouse support

## 🤝 Đóng góp

Mọi đóng góp đều được chào đón! Hãy tạo issue hoặc pull request.

## 📄 License

MIT License

## 👨‍💻 Tác giả

Được xây dựng với ❤️ bằng Python và Pandas

---

**Lưu ý**: Tool này được thiết kế để chạy trên máy local. Nếu bạn cần deploy lên server hoặc tích hợp với hệ thống khác, vui lòng liên hệ để được hỗ trợ.
