# 🎯 BẮT ĐẦU TẠI ĐÂY!

## Chào mừng bạn đến với Inventory Tracker! 👋

Tool theo dõi & dự báo tồn kho **real-time** từ Excel đã sẵn sàng sử dụng.

---

## ⚡ Bắt đầu nhanh (3 bước)

### Bước 1: Cài đặt
```bash
cd inventory-tracker
pip install -r requirements.txt
python create_template.py
```

### Bước 2: Chạy
```bash
cd src
python main.py --file ../data/inventory_template.xlsx
```

### Bước 3: Test
1. Mở file `data/inventory_template.xlsx`
2. Chỉnh sửa số liệu trong sheet Onhand/Coming/Sales
3. Lưu file (Ctrl+S)
4. Xem sheet RESULT - đã cập nhật! ✨

---

## 📚 Tài liệu đầy đủ

Chọn tài liệu phù hợp với bạn:

### 🇻🇳 Tiếng Việt (Khuyên dùng)
📖 **[HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md)**
- Hướng dẫn chi tiết nhất
- Giải thích từng bước
- Ví dụ thực tế
- Xử lý lỗi thường gặp

### 🇬🇧 English
📖 **[README.md](inventory-tracker/README.md)** - Full documentation  
📖 **[QUICKSTART.md](inventory-tracker/QUICKSTART.md)** - Quick guide

### 📊 Tổng quan dự án
📖 **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Tóm tắt toàn bộ dự án

---

## 🎯 Yêu cầu đã hoàn thành

✅ **Dữ liệu đầu vào**: 3 sheets Excel (Onhand, Coming, Sales)  
✅ **Logic xử lý**: Tính tồn kho lũy kế chính xác  
✅ **Real-time**: Tự động cập nhật khi Excel thay đổi  
✅ **Output**: Kết quả trong sheet RESULT  

---

## 🏗️ Cấu trúc dữ liệu

### Sheet Onhand (Tồn hiện tại)
```
SKU    | Qty
-------|-----
SKU001 | 100
```

### Sheet Coming (Hàng sắp về)
```
SKU    | Qty | ETA Date
-------|-----|------------
SKU001 | 50  | 2026-04-25
```

### Sheet Sales (Đơn hàng)
```
SKU    | Qty | Delivery Date
-------|-----|---------------
SKU001 | 30  | 2026-04-24
```

### Sheet RESULT (Tự động tạo)
```
Date       | SKU    | Qty  | Available Stock
-----------|--------|------|----------------
2026-04-23 | SKU001 | 100  | 100
2026-04-24 | SKU001 | -30  | 70
2026-04-25 | SKU001 | 50   | 120
```

---

## 💡 Cách hoạt động

```
1. Bạn chỉnh sửa Excel
         ↓
2. Tool phát hiện thay đổi (1-2 giây)
         ↓
3. Tự động tính toán lại
         ↓
4. Cập nhật sheet RESULT
         ↓
5. Bạn xem kết quả ngay!
```

---

## 🚀 Sử dụng với file của bạn

```bash
cd src
python main.py --file "C:\path\to\your\file.xlsx"
```

**Lưu ý**: File Excel của bạn phải có 3 sheets: Onhand, Coming, Sales

---

## ❓ Câu hỏi thường gặp

**Q: Cần internet không?**  
A: Không, tool chạy hoàn toàn offline.

**Q: Dữ liệu có an toàn không?**  
A: Có, mọi dữ liệu được xử lý trên máy bạn.

**Q: Có thể dùng với file lớn không?**  
A: Có, tool xử lý được file >10,000 rows.

**Q: Tool có sửa dữ liệu gốc không?**  
A: Không, tool chỉ ghi kết quả vào sheet RESULT.

---

## 🐛 Gặp lỗi?

1. Xem phần "Xử lý lỗi" trong [HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md)
2. Kiểm tra logs: `inventory-tracker/logs/inventory_tracker.log`
3. Chạy test: `python inventory-tracker/test_tool.py`

---

## 📞 Cần hỗ trợ?

Đọc tài liệu chi tiết:
- 🇻🇳 [HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md)
- 🇬🇧 [README.md](inventory-tracker/README.md)
- ⚡ [QUICKSTART.md](inventory-tracker/QUICKSTART.md)

---

## 🎉 Chúc bạn sử dụng thành công!

**Tip**: Bookmark file này để dễ tìm lại sau! 📌
