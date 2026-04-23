---
name: inventory-tracker
description: Xây dựng và quản lý hệ thống theo dõi tồn kho real-time từ Excel. Sử dụng skill này khi user cần tạo tool theo dõi tồn kho tự động, tính toán tồn kho lũy kế theo thời gian, xử lý dữ liệu Onhand/Coming/Sales, hoặc cần hệ thống cập nhật tự động khi Excel thay đổi. Skill này đặc biệt hữu ích cho quản lý inventory với dữ liệu từ nhiều nguồn (tồn hiện tại, hàng sắp về, đơn hàng) và cần tính toán tồn kho tương lai.
---

# Inventory Tracker Skill

Skill này giúp xây dựng hệ thống theo dõi và dự báo tồn kho real-time từ dữ liệu Excel.

## Khi nào sử dụng skill này

Sử dụng skill này khi user:
- Cần theo dõi tồn kho từ file Excel với nhiều sheet dữ liệu
- Muốn tính toán tồn kho lũy kế (cumulative) theo thời gian
- Cần hệ thống tự động cập nhật khi dữ liệu Excel thay đổi
- Có dữ liệu từ nhiều nguồn: tồn hiện tại, hàng sắp về, đơn hàng
- Muốn dự báo tồn kho tương lai dựa trên lịch nhập/xuất

## Cấu trúc dữ liệu đầu vào

### Sheet Onhand (Tồn kho hiện tại)
- SKU: Mã sản phẩm
- Qty: Số lượng tồn
- Date: Ngày kiểm kê (optional)

### Sheet Coming (Hàng sắp về)
- SKU: Mã sản phẩm
- Qty: Số lượng sẽ về
- ETA Date: Ngày dự kiến về

### Sheet Sales (Đơn hàng)
- SKU: Mã sản phẩm
- Qty: Số lượng bán
- Delivery Date: Ngày giao hàng

## Logic tính toán

### Nguyên tắc cơ bản
1. **Onhand**: Cộng vào tồn kho (inventory += qty)
2. **Coming**: Cộng vào tồn kho theo ETA Date (inventory += qty at ETA Date)
3. **Sales**: Trừ khỏi tồn kho theo Delivery Date (inventory -= qty at Delivery Date)

### Tính toán lũy kế
- Tồn kho được tính theo dạng cumulative cho từng SKU
- Sắp xếp các sự kiện theo thời gian (Date, ETA Date, Delivery Date)
- Tính toán tuần tự từ ngày hiện tại đến tương lai

### Công thức
```
Available Stock[date][sku] = 
  Onhand[sku] 
  + SUM(Coming[sku] where ETA Date <= date)
  - SUM(Sales[sku] where Delivery Date <= date)
```

## Cấu trúc tool

### 1. Core Module (inventory_calculator.py)
Chứa logic tính toán chính:
- Đọc dữ liệu từ 3 sheets
- Xử lý và chuẩn hóa dữ liệu
- Tính toán tồn kho lũy kế theo thời gian
- Xuất kết quả ra sheet RESULT

### 2. File Watcher (file_watcher.py)
Theo dõi thay đổi file Excel:
- Sử dụng watchdog library để monitor file
- Tự động trigger tính toán khi file thay đổi
- Debounce để tránh tính toán quá nhiều lần

### 3. Main Application (main.py)
Entry point của ứng dụng:
- Khởi động file watcher
- Quản lý lifecycle của tool
- Logging và error handling

### 4. Configuration (config.py)
Cấu hình hệ thống:
- Đường dẫn file Excel
- Tên các sheets
- Tên các columns
- Các tham số khác

## Cách triển khai

### Bước 1: Cài đặt dependencies
```bash
pip install pandas openpyxl watchdog
```

### Bước 2: Cấu trúc thư mục
```
inventory-tracker/
├── src/
│   ├── inventory_calculator.py
│   ├── file_watcher.py
│   ├── config.py
│   └── main.py
├── data/
│   └── inventory_template.xlsx
├── logs/
├── requirements.txt
└── README.md
```

### Bước 3: Chạy tool
```bash
python src/main.py --file path/to/inventory.xlsx
```

## Output format

Sheet RESULT sẽ có cấu trúc:
| Date       | SKU    | Qty | Available Stock |
|------------|--------|-----|-----------------|
| 2026-04-23 | SKU001 | 100 | 100             |
| 2026-04-24 | SKU001 | -20 | 80              |
| 2026-04-25 | SKU001 | 50  | 130             |

Trong đó:
- **Date**: Ngày xảy ra sự kiện
- **SKU**: Mã sản phẩm
- **Qty**: Số lượng thay đổi (+ là nhập, - là xuất)
- **Available Stock**: Tồn kho lũy kế tại thời điểm đó

## Best practices

1. **Data validation**: Kiểm tra dữ liệu đầu vào trước khi tính toán
2. **Error handling**: Xử lý các trường hợp thiếu dữ liệu, sai format
3. **Performance**: Optimize cho file Excel lớn (>10k rows)
4. **Logging**: Ghi log mọi thao tác để debug
5. **Backup**: Tự động backup trước khi ghi kết quả

## Xử lý edge cases

- **SKU không tồn tại trong Onhand**: Khởi tạo với qty = 0
- **Date format khác nhau**: Chuẩn hóa về datetime
- **Tồn kho âm**: Cảnh báo nhưng vẫn tính toán
- **Duplicate entries**: Cộng dồn các entries cùng SKU và Date
- **Missing dates**: Điền các ngày trống với tồn kho không đổi

## Mở rộng tương lai

- Thêm dự báo bằng ML (Moving Average, ARIMA)
- Cảnh báo tồn kho thấp/cao
- Dashboard web với real-time updates
- Export báo cáo PDF/Excel
- Integration với ERP systems
