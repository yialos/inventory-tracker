# 📊 INVENTORY TRACKER - DỰ ÁN HOÀN THÀNH

## 🎉 Chúc mừng! Dự án đã hoàn thành 100%

Tool theo dõi & dự báo tồn kho **real-time** từ Excel đã sẵn sàng sử dụng!

---

## 🚀 BẮT ĐẦU NGAY

### Đọc file này trước: 👇
📖 **[START_HERE.md](START_HERE.md)** - Hướng dẫn bắt đầu nhanh

### Hoặc đọc tài liệu chi tiết:
- 🇻🇳 **[HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md)** - Hướng dẫn đầy đủ bằng Tiếng Việt
- 🇬🇧 **[README.md](inventory-tracker/README.md)** - Full English documentation
- ⚡ **[QUICKSTART.md](inventory-tracker/QUICKSTART.md)** - Quick start guide
- 📊 **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Tóm tắt dự án

---

## ⚡ Cài đặt & Chạy (3 bước)

```bash
# Bước 1: Cài đặt
cd inventory-tracker
pip install -r requirements.txt
python create_template.py

# Bước 2: Chạy tool
cd src
python main.py --file ../data/inventory_template.xlsx

# Bước 3: Test
# Mở file Excel, chỉnh sửa, lưu → Xem sheet RESULT đã cập nhật!
```

---

## 📁 Cấu trúc dự án

```
📦 Dự án
├── 📄 START_HERE.md                    ← BẮT ĐẦU TẠI ĐÂY!
├── 📄 GETTING_STARTED.md               ← Hướng dẫn bắt đầu
├── 📄 PROJECT_SUMMARY.md               ← Tóm tắt dự án
│
└── 📁 inventory-tracker/               ← Tool chính
    ├── 📁 src/                         ← Mã nguồn
    │   ├── main.py                     ← Entry point
    │   ├── inventory_calculator.py     ← Logic tính toán
    │   ├── file_watcher.py            ← Real-time monitoring
    │   └── config.py                   ← Cấu hình
    │
    ├── 📁 data/                        ← File Excel
    │   └── inventory_template.xlsx     ← File mẫu (tự động tạo)
    │
    ├── 📁 logs/                        ← Logs (tự động tạo)
    │
    ├── 📄 requirements.txt             ← Python packages
    ├── 📄 create_template.py           ← Tạo file Excel mẫu
    ├── 📄 test_tool.py                ← Test script
    ├── 📄 setup.bat                    ← Setup tự động (Windows)
    ├── 📄 run.bat                      ← Chạy nhanh (Windows)
    │
    └── 📚 Documentation/
        ├── README.md                   ← English docs
        ├── QUICKSTART.md               ← Quick guide
        ├── HUONG_DAN_TIENG_VIET.md    ← Tiếng Việt (chi tiết nhất)
        ├── SKILL.md                    ← AI skill docs
        └── CHANGELOG.md                ← Version history
```

---

## ✨ Tính năng

✅ **Real-time monitoring** - Tự động cập nhật khi Excel thay đổi  
✅ **Cumulative calculation** - Tính tồn kho lũy kế theo thời gian  
✅ **Multi-source data** - Xử lý Onhand + Coming + Sales  
✅ **Future forecasting** - Dự báo tồn kho tương lai  
✅ **Auto-save results** - Kết quả tự động ghi vào sheet RESULT  
✅ **Easy to use** - Không cần kiến thức lập trình  
✅ **Full documentation** - Tài liệu đầy đủ 2 ngôn ngữ  

---

## 🎯 Yêu cầu đã hoàn thành

### ✅ 1. Dữ liệu đầu vào (Excel)
- ✅ Sheet Onhand (tồn kho hiện tại)
- ✅ Sheet Coming (hàng sắp về)
- ✅ Sheet Sales (đơn hàng)

### ✅ 2. Logic xử lý
- ✅ Onhand: cộng tồn
- ✅ Coming: cộng tồn theo ETA Date
- ✅ Sales: trừ tồn theo Delivery Date
- ✅ Tính toán lũy kế theo thời gian cho từng SKU

### ✅ 3. Real-time (quan trọng)
- ✅ Tự động phát hiện khi user chỉnh sửa Excel
- ✅ Tự động chạy lại logic
- ✅ Tự động cập nhật kết quả ngay

### ✅ 4. Output
- ✅ Kết quả hiển thị trong sheet RESULT
- ✅ Bao gồm: Date, SKU, Qty, Available Stock
- ✅ Thể hiện tồn kho hiện tại và tương lai

---

## 📊 Ví dụ

### Input:
```
Onhand:  SKU001 = 100
Coming:  SKU001 = 50 (ETA: 25/04)
Sales:   SKU001 = 30 (Delivery: 24/04)
```

### Output (Sheet RESULT):
```
Date       | SKU    | Qty  | Available Stock
-----------|--------|------|----------------
2026-04-23 | SKU001 | 100  | 100            ← Tồn ban đầu
2026-04-24 | SKU001 | -30  | 70             ← Sau khi bán
2026-04-25 | SKU001 | 50   | 120            ← Sau khi nhập
```

---

## 🔧 Công nghệ

- **Python 3.8+** - Ngôn ngữ lập trình
- **Pandas** - Xử lý dữ liệu Excel
- **OpenPyXL** - Đọc/ghi Excel
- **Watchdog** - Real-time file monitoring
- **Python-dateutil** - Xử lý ngày tháng

---

## 📚 Tài liệu

| File | Mô tả | Ngôn ngữ |
|------|-------|----------|
| [START_HERE.md](START_HERE.md) | Bắt đầu tại đây | 🇻🇳 |
| [HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md) | Hướng dẫn chi tiết nhất | 🇻🇳 |
| [README.md](inventory-tracker/README.md) | Full documentation | 🇬🇧 |
| [QUICKSTART.md](inventory-tracker/QUICKSTART.md) | Quick guide | 🇬🇧 |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Tóm tắt dự án | 🇻🇳 |
| [GETTING_STARTED.md](GETTING_STARTED.md) | Getting started | 🇻🇳 |

---

## 🎓 Skills đã tạo

Dự án này cũng tạo ra một **AI skill** có thể tái sử dụng:

📖 **[inventory-tracker/SKILL.md](inventory-tracker/SKILL.md)**

Skill này giúp AI agent:
- Hiểu cách xây dựng hệ thống inventory tracking
- Biết cách xử lý dữ liệu từ nhiều nguồn
- Tính toán cumulative inventory
- Implement real-time file watching
- Best practices cho inventory management

---

## 🚀 Mở rộng tương lai

Tool này có thể mở rộng thêm:
- [ ] Dashboard web với charts
- [ ] Dự báo bằng Machine Learning
- [ ] Cảnh báo qua email
- [ ] Export báo cáo PDF
- [ ] Tích hợp ERP systems
- [ ] Multi-warehouse support

---

## ❓ Câu hỏi thường gặp

**Q: Tool có cần internet không?**  
A: Không, tool chạy hoàn toàn offline.

**Q: Dữ liệu có được gửi đi đâu không?**  
A: Không, mọi dữ liệu được xử lý và lưu trên máy bạn.

**Q: Có thể dùng với file Excel lớn không?**  
A: Có, tool được tối ưu cho file lớn (>10k rows).

**Q: Tool có sửa dữ liệu gốc không?**  
A: Không, tool chỉ đọc 3 sheets gốc và ghi kết quả vào sheet RESULT.

---

## 🐛 Gặp vấn đề?

1. Đọc phần "Xử lý lỗi" trong [HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md)
2. Kiểm tra logs: `inventory-tracker/logs/inventory_tracker.log`
3. Chạy test: `python inventory-tracker/test_tool.py`

---

## 📞 Hỗ trợ

Chọn tài liệu phù hợp:
- **Người mới bắt đầu**: [START_HERE.md](START_HERE.md)
- **Hướng dẫn chi tiết**: [HUONG_DAN_TIENG_VIET.md](inventory-tracker/HUONG_DAN_TIENG_VIET.md)
- **Quick guide**: [QUICKSTART.md](inventory-tracker/QUICKSTART.md)
- **Tổng quan dự án**: [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

---

## 🎉 Hoàn thành!

Dự án đã sẵn sàng sử dụng. Chúc bạn thành công! 🚀

**Next step**: Đọc [START_HERE.md](START_HERE.md) để bắt đầu!

---

## 📝 License

MIT License - Tự do sử dụng và chỉnh sửa

## 👨‍💻 Tác giả

Được xây dựng với ❤️ bằng Python, Pandas, và Watchdog
