# 📊 HƯỚNG DẪN SỬ DỤNG TOOL THEO DÕI TỒN KHO

## 🎯 Giới thiệu

Tool này giúp bạn theo dõi tồn kho **tự động** và **real-time** từ file Excel. Khi bạn chỉnh sửa dữ liệu trong Excel, tool sẽ tự động tính toán lại và cập nhật kết quả ngay lập tức.

### Tính năng chính:

✅ **Tự động cập nhật**: Chỉ cần lưu file Excel, kết quả tự động cập nhật  
✅ **Tính tồn kho lũy kế**: Tính tồn kho theo thời gian cho từng SKU  
✅ **Dự báo tương lai**: Biết được tồn kho trong tương lai dựa trên hàng sắp về và đơn hàng  
✅ **Dễ sử dụng**: Chỉ cần Excel, không cần kiến thức lập trình  

## 📋 Yêu cầu

- **Python 3.8 trở lên** (tải tại: https://www.python.org/downloads/)
- **Microsoft Excel** hoặc LibreOffice Calc
- **Windows/Mac/Linux**

## 🚀 Cài đặt (Chỉ làm 1 lần)

### Cách 1: Tự động (Windows)

1. Mở thư mục `inventory-tracker`
2. Double-click vào file `setup.bat`
3. Đợi cài đặt hoàn tất
4. Xong! ✨

### Cách 2: Thủ công

Mở Command Prompt hoặc Terminal, gõ lần lượt:

```bash
cd inventory-tracker
pip install -r requirements.txt
python create_template.py
```

## 📊 Chuẩn bị dữ liệu Excel

File Excel của bạn cần có **3 sheets** với cấu trúc như sau:

### Sheet 1: Onhand (Tồn kho hiện tại)

Danh sách tồn kho hiện có trong kho.

| SKU    | Qty |
|--------|-----|
| SKU001 | 100 |
| SKU002 | 50  |
| SKU003 | 200 |

**Giải thích:**
- `SKU`: Mã sản phẩm
- `Qty`: Số lượng tồn hiện tại

### Sheet 2: Coming (Hàng sắp về)

Danh sách hàng sẽ nhập kho trong tương lai.

| SKU    | Qty | ETA Date   |
|--------|-----|------------|
| SKU001 | 50  | 2026-04-25 |
| SKU002 | 100 | 2026-04-27 |
| SKU003 | 30  | 2026-04-30 |

**Giải thích:**
- `SKU`: Mã sản phẩm
- `Qty`: Số lượng sẽ về
- `ETA Date`: Ngày dự kiến về kho (định dạng: YYYY-MM-DD hoặc DD/MM/YYYY)

### Sheet 3: Sales (Đơn hàng)

Danh sách đơn hàng cần xuất kho.

| SKU    | Qty | Delivery Date |
|--------|-----|---------------|
| SKU001 | 30  | 2026-04-24    |
| SKU002 | 20  | 2026-04-26    |
| SKU003 | 50  | 2026-04-28    |

**Giải thích:**
- `SKU`: Mã sản phẩm
- `Qty`: Số lượng cần xuất
- `Delivery Date`: Ngày giao hàng (định dạng: YYYY-MM-DD hoặc DD/MM/YYYY)

### Sheet 4: RESULT (Tự động tạo)

Sheet này sẽ được tool tự động tạo và cập nhật. **KHÔNG** cần tạo thủ công.

## 🎮 Cách sử dụng

### Bước 1: Khởi động tool

#### Cách 1: Tự động (Windows)

Double-click vào file `run.bat`

#### Cách 2: Thủ công

```bash
cd inventory-tracker/src
python main.py --file ../data/inventory_template.xlsx
```

Hoặc với file Excel của bạn:

```bash
python main.py --file "C:\Users\YourName\Documents\inventory.xlsx"
```

### Bước 2: Sử dụng

Sau khi tool chạy, bạn sẽ thấy:

```
============================================================
📊 Inventory Tracker Started
============================================================
Watching: inventory_template.xlsx
Location: C:\...\inventory-tracker\data

The tool will automatically recalculate inventory when you:
  • Edit Onhand sheet
  • Edit Coming sheet
  • Edit Sales sheet

Results will be updated in the RESULT sheet.

Press Ctrl+C to stop...
============================================================

Running initial calculation...
✓ Initial calculation completed
```

### Bước 3: Chỉnh sửa Excel

1. Mở file Excel (ví dụ: `data/inventory_template.xlsx`)
2. Chỉnh sửa dữ liệu trong sheet **Onhand**, **Coming**, hoặc **Sales**
3. Lưu file (Ctrl+S hoặc Cmd+S)
4. Đợi 2-3 giây
5. Xem sheet **RESULT** - dữ liệu đã được cập nhật! ✨

Tool sẽ hiển thị thông báo:

```
✓ Inventory updated at 14:30:25
```

### Bước 4: Xem kết quả

Mở sheet **RESULT** trong file Excel để xem kết quả:

| Date       | SKU    | Qty  | Available Stock |
|------------|--------|------|-----------------|
| 2026-04-23 | SKU001 | 100  | 100             |
| 2026-04-24 | SKU001 | -30  | 70              |
| 2026-04-25 | SKU001 | 50   | 120             |
| 2026-04-23 | SKU002 | 50   | 50              |
| 2026-04-26 | SKU002 | -20  | 30              |
| 2026-04-27 | SKU002 | 100  | 130             |

**Giải thích các cột:**

- **Date**: Ngày xảy ra sự kiện (nhập/xuất kho)
- **SKU**: Mã sản phẩm
- **Qty**: Số lượng thay đổi
  - Số dương (+): Nhập kho (từ Onhand hoặc Coming)
  - Số âm (-): Xuất kho (từ Sales)
- **Available Stock**: Tồn kho lũy kế tại thời điểm đó

### Bước 5: Dừng tool

Khi muốn dừng tool, nhấn `Ctrl+C` trong cửa sổ Command Prompt/Terminal.

## 💡 Ví dụ thực tế

### Tình huống:

Bạn có:
- **Tồn hiện tại**: SKU001 = 100 cái (ngày 23/04)
- **Hàng sắp về**: SKU001 = 50 cái (ngày 25/04)
- **Đơn hàng**: SKU001 = 30 cái (giao ngày 24/04)

### Kết quả tool tính:

| Date       | SKU    | Qty  | Available Stock | Giải thích                    |
|------------|--------|------|-----------------|-------------------------------|
| 2026-04-23 | SKU001 | 100  | 100             | Tồn ban đầu                   |
| 2026-04-24 | SKU001 | -30  | 70              | Xuất 30 → còn 70              |
| 2026-04-25 | SKU001 | 50   | 120             | Nhập thêm 50 → tổng 120       |

### Ý nghĩa:

- **Ngày 23/04**: Bạn có 100 cái trong kho
- **Ngày 24/04**: Sau khi giao hàng, còn 70 cái
- **Ngày 25/04**: Hàng về, tổng cộng 120 cái

→ Bạn biết được chính xác tồn kho ở mỗi thời điểm!

## 🔧 Tùy chỉnh

### Thay đổi tên sheets hoặc cột

Nếu file Excel của bạn có tên sheets hoặc cột khác, sửa file `src/config.py`:

```python
# Tên các sheets
SHEET_ONHAND = "Ton_Kho"      # Thay vì "Onhand"
SHEET_COMING = "Hang_Ve"      # Thay vì "Coming"
SHEET_SALES = "Don_Hang"      # Thay vì "Sales"
SHEET_RESULT = "KET_QUA"      # Thay vì "RESULT"

# Tên các cột
ONHAND_COLS = {
    'sku': 'Ma_SP',           # Thay vì "SKU"
    'qty': 'So_Luong'         # Thay vì "Qty"
}

COMING_COLS = {
    'sku': 'Ma_SP',
    'qty': 'So_Luong',
    'eta_date': 'Ngay_Ve'     # Thay vì "ETA Date"
}

SALES_COLS = {
    'sku': 'Ma_SP',
    'qty': 'So_Luong',
    'delivery_date': 'Ngay_Giao'  # Thay vì "Delivery Date"
}
```

### Thay đổi thời gian chờ

Mặc định tool đợi 2 giây sau khi bạn lưu file mới tính toán (để tránh tính nhiều lần). Để thay đổi:

```python
# Trong file src/config.py
DEBOUNCE_DELAY = 5  # Đợi 5 giây thay vì 2 giây
```

## ❓ Xử lý lỗi thường gặp

### 1. Lỗi: "Required sheet not found"

**Nguyên nhân**: Thiếu sheet Onhand, Coming, hoặc Sales

**Giải pháp**: 
- Kiểm tra file Excel có đủ 3 sheets
- Kiểm tra tên sheets có đúng không (phân biệt chữ hoa/thường)

### 2. Lỗi: "Missing required columns"

**Nguyên nhân**: Thiếu cột SKU, Qty, hoặc Date

**Giải pháp**:
- Kiểm tra tên cột có đúng không
- Đảm bảo không có khoảng trắng thừa trong tên cột

### 3. Tool không tự động cập nhật

**Nguyên nhân**: 
- Tool bị tắt
- File đang mở bởi nhiều chương trình
- Chưa lưu file

**Giải pháp**:
- Kiểm tra tool còn chạy không
- Đóng các chương trình khác đang mở file
- Nhấn Ctrl+S để lưu file
- Đợi 2-3 giây

### 4. Lỗi: "ModuleNotFoundError: No module named 'pandas'"

**Nguyên nhân**: Chưa cài đặt Python packages

**Giải pháp**:
```bash
pip install pandas openpyxl watchdog
```

### 5. Tồn kho bị âm

**Không phải lỗi!** Tool vẫn tính toán bình thường. Tồn kho âm có nghĩa là:
- Bạn đã bán nhiều hơn số lượng có trong kho
- Cần nhập thêm hàng

## 📝 Xem logs

Nếu gặp vấn đề, xem file log để biết chi tiết:

```
inventory-tracker/logs/inventory_tracker.log
```

Hoặc xem real-time:

```bash
tail -f logs/inventory_tracker.log
```

## 🎨 Mở rộng trong tương lai

Tool này có thể mở rộng thêm:

- [ ] Dashboard web với biểu đồ
- [ ] Dự báo bằng AI/Machine Learning
- [ ] Cảnh báo tồn kho thấp qua email
- [ ] Xuất báo cáo PDF
- [ ] Kết nối với hệ thống ERP
- [ ] Quản lý nhiều kho

## 💬 Hỗ trợ

Nếu gặp vấn đề hoặc cần hỗ trợ, vui lòng:

1. Kiểm tra phần "Xử lý lỗi thường gặp" ở trên
2. Xem file log: `logs/inventory_tracker.log`
3. Đọc file README.md để biết thêm chi tiết

## 🎉 Chúc bạn sử dụng tool hiệu quả!

---

**Lưu ý quan trọng:**

- Tool này chạy trên máy tính của bạn, không cần internet
- Dữ liệu của bạn được lưu hoàn toàn trên máy, không gửi đi đâu
- Nên backup file Excel trước khi sử dụng lần đầu
- Tool chỉ **đọc** và **ghi sheet RESULT**, không sửa các sheet khác
