# 🚀 BẮT ĐẦU VỚI INVENTORY TRACKER

## 📦 Dự án đã hoàn thành!

Tool theo dõi & dự báo tồn kho real-time từ Excel đã được xây dựng hoàn chỉnh.

## 📁 Cấu trúc dự án

```
inventory-tracker/
├── src/                          # Mã nguồn chính
│   ├── main.py                   # Entry point
│   ├── inventory_calculator.py   # Logic tính toán
│   ├── file_watcher.py          # Theo dõi file thay đổi
│   └── config.py                # Cấu hình
├── data/                         # Thư mục chứa file Excel
├── logs/                         # Logs (tự động tạo)
├── requirements.txt              # Python dependencies
├── create_template.py            # Script tạo file Excel mẫu
├── test_tool.py                 # Script test
├── setup.bat                    # Setup tự động (Windows)
├── run.bat                      # Chạy tool (Windows)
├── README.md                    # Tài liệu đầy đủ (English)
├── QUICKSTART.md                # Hướng dẫn nhanh (English)
├── HUONG_DAN_TIENG_VIET.md     # Hướng dẫn chi tiết (Tiếng Việt)
└── SKILL.md                     # Skill documentation
```

## 🎯 Các bước tiếp theo

### Bước 1: Cài đặt (Chỉ làm 1 lần)

#### Windows:
```bash
cd inventory-tracker
setup.bat
```

#### Mac/Linux:
```bash
cd inventory-tracker
pip install -r requirements.txt
python create_template.py
```

### Bước 2: Chạy tool

#### Windows:
```bash
run.bat
```

#### Mac/Linux:
```bash
cd src
python main.py --file ../data/inventory_template.xlsx
```

### Bước 3: Test với file mẫu

1. Tool sẽ tự động chạy và tính toán lần đầu
2. Mở file `data/inventory_template.xlsx`
3. Chỉnh sửa dữ liệu trong sheet Onhand/Coming/Sales
4. Lưu file (Ctrl+S)
5. Xem sheet RESULT - đã cập nhật tự động! ✨

### Bước 4: Sử dụng với file của bạn

```bash
cd src
python main.py --file "đường/dẫn/đến/file/của/bạn.xlsx"
```

## 📚 Tài liệu

- **Tiếng Việt**: Đọc `inventory-tracker/HUONG_DAN_TIENG_VIET.md`
- **English**: Đọc `inventory-tracker/README.md`
- **Quick Start**: Đọc `inventory-tracker/QUICKSTART.md`

## ✨ Tính năng chính

✅ **Real-time monitoring**: Tự động cập nhật khi Excel thay đổi  
✅ **Cumulative calculation**: Tính tồn kho lũy kế theo thời gian  
✅ **Multi-source data**: Xử lý Onhand + Coming + Sales  
✅ **Future forecasting**: Biết tồn kho tương lai  
✅ **Auto-save results**: Kết quả tự động ghi vào sheet RESULT  

## 🔧 Yêu cầu dữ liệu Excel

File Excel cần có **3 sheets**:

### 1. Onhand (Tồn kho hiện tại)
```
SKU    | Qty
-------|-----
SKU001 | 100
SKU002 | 50
```

### 2. Coming (Hàng sắp về)
```
SKU    | Qty | ETA Date
-------|-----|------------
SKU001 | 50  | 2026-04-25
SKU002 | 100 | 2026-04-27
```

### 3. Sales (Đơn hàng)
```
SKU    | Qty | Delivery Date
-------|-----|---------------
SKU001 | 30  | 2026-04-24
SKU002 | 20  | 2026-04-26
```

## 📊 Kết quả

Sheet **RESULT** sẽ tự động được tạo với cấu trúc:

```
Date       | SKU    | Qty  | Available Stock
-----------|--------|------|----------------
2026-04-23 | SKU001 | 100  | 100
2026-04-24 | SKU001 | -30  | 70
2026-04-25 | SKU001 | 50   | 120
```

## 💡 Logic tính toán

```
Available Stock[date][sku] = 
  Onhand[sku] 
  + SUM(Coming[sku] where ETA Date <= date)
  - SUM(Sales[sku] where Delivery Date <= date)
```

## ❓ Câu hỏi thường gặp

### Q: Tool có cần internet không?
A: Không, tool chạy hoàn toàn offline trên máy bạn.

### Q: Dữ liệu có được gửi đi đâu không?
A: Không, mọi dữ liệu được xử lý và lưu trên máy bạn.

### Q: Có thể dùng với file Excel lớn không?
A: Có, tool được tối ưu cho file lớn (>10k rows).

### Q: Có thể tùy chỉnh tên sheets/cột không?
A: Có, sửa file `src/config.py`.

### Q: Tool có sửa dữ liệu gốc không?
A: Không, tool chỉ đọc 3 sheets gốc và ghi kết quả vào sheet RESULT.

## 🐛 Gặp lỗi?

1. Xem phần "Xử lý lỗi" trong `HUONG_DAN_TIENG_VIET.md`
2. Kiểm tra logs: `logs/inventory_tracker.log`
3. Chạy test: `python test_tool.py`

## 🎨 Mở rộng tương lai

Tool này có thể mở rộng thêm:
- Dashboard web với charts
- Dự báo bằng Machine Learning
- Cảnh báo qua email
- Export báo cáo PDF
- Tích hợp ERP

## 🎉 Chúc bạn sử dụng thành công!

Nếu cần hỗ trợ, đọc tài liệu chi tiết trong thư mục `inventory-tracker/`.
