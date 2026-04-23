# 🚀 Quick Start Guide

Hướng dẫn nhanh để bắt đầu sử dụng Inventory Tracker trong 5 phút!

## Bước 1: Cài đặt Python packages

```bash
cd inventory-tracker
pip install -r requirements.txt
```

**Lưu ý**: Nếu gặp lỗi, thử:
```bash
pip install pandas openpyxl watchdog python-dateutil
```

## Bước 2: Tạo file Excel mẫu

```bash
python create_template.py
```

File mẫu sẽ được tạo tại: `data/inventory_template.xlsx`

## Bước 3: Chạy tool

### Cách 1: Real-time mode (Khuyên dùng)

```bash
cd src
python main.py --file ../data/inventory_template.xlsx
```

Tool sẽ chạy và theo dõi file. Bây giờ:

1. Mở file `data/inventory_template.xlsx` bằng Excel
2. Thử chỉnh sửa dữ liệu trong sheet **Onhand**, **Coming**, hoặc **Sales**
3. Lưu file (Ctrl+S)
4. Xem sheet **RESULT** - dữ liệu đã được cập nhật tự động! ✨

### Cách 2: Run once (Chạy 1 lần)

```bash
cd src
python main.py --file ../data/inventory_template.xlsx --once
```

## Bước 4: Sử dụng với file Excel của bạn

Để sử dụng với file Excel của riêng bạn:

1. Đảm bảo file có 3 sheets: **Onhand**, **Coming**, **Sales**
2. Đảm bảo các cột đúng tên:
   - Onhand: `SKU`, `Qty`
   - Coming: `SKU`, `Qty`, `ETA Date`
   - Sales: `SKU`, `Qty`, `Delivery Date`
3. Chạy tool:

```bash
cd src
python main.py --file "đường/dẫn/đến/file/của/bạn.xlsx"
```

## 🎯 Test nhanh

Sau khi chạy tool, thử test như sau:

1. Mở `data/inventory_template.xlsx`
2. Trong sheet **Onhand**, thay đổi Qty của SKU001 từ 100 → 150
3. Lưu file
4. Xem sheet **RESULT** - Available Stock của SKU001 đã tăng lên 50!

## ❓ Gặp vấn đề?

### Lỗi: ModuleNotFoundError
```bash
pip install pandas openpyxl watchdog
```

### Lỗi: File not found
Kiểm tra đường dẫn file Excel có đúng không:
```bash
python main.py --file "../data/inventory_template.xlsx"
```

### Tool không tự động cập nhật
- Đảm bảo tool đang chạy (không bị tắt)
- Đảm bảo bạn đã lưu file Excel (Ctrl+S)
- Đợi 2-3 giây sau khi lưu

## 📊 Hiểu kết quả

Sheet **RESULT** có 4 cột:

- **Date**: Ngày xảy ra sự kiện
- **SKU**: Mã sản phẩm
- **Qty**: Số lượng thay đổi (+ là nhập, - là xuất)
- **Available Stock**: Tồn kho lũy kế tại thời điểm đó

Ví dụ:
```
Date       | SKU    | Qty  | Available Stock
-----------|--------|------|----------------
2026-04-23 | SKU001 | 100  | 100            (tồn ban đầu)
2026-04-24 | SKU001 | -30  | 70             (bán 30)
2026-04-25 | SKU001 | 50   | 120            (nhập thêm 50)
```

## 🎉 Xong!

Bây giờ bạn đã có tool theo dõi tồn kho real-time hoạt động!

Đọc thêm trong [README.md](README.md) để biết thêm chi tiết.
