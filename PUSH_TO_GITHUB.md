# 🚀 Hướng dẫn đẩy code lên GitHub

## ✅ Đã hoàn thành:
- ✅ Git đã được cấu hình với user: Tuan
- ✅ Git đã được cấu hình với email: tuanprobg123000@gmail.com
- ✅ Code đã được commit (42 files)
- ✅ Branch đã đổi sang main

## 📝 Bước tiếp theo:

### Bước 1: Tạo repository trên GitHub

1. Vào: https://github.com/new
2. Điền thông tin:
   - **Repository name**: `inventory-tracker`
   - **Description**: `Real-time inventory tracking and forecasting tool from Excel`
   - Chọn **Public** (hoặc Private nếu muốn)
   - **KHÔNG** tick "Initialize this repository with a README"
3. Click **Create repository**

### Bước 2: Kết nối và đẩy code

Sau khi tạo repository, GitHub sẽ hiển thị URL. Copy URL đó và chạy:

```bash
# Thay YOUR_USERNAME bằng username GitHub của bạn
git remote add origin https://github.com/YOUR_USERNAME/inventory-tracker.git
git push -u origin main
```

Ví dụ nếu username của bạn là `Tuan`:
```bash
git remote add origin https://github.com/Tuan/inventory-tracker.git
git push -u origin main
```

### Bước 3: Nhập thông tin đăng nhập

Khi chạy `git push`, GitHub sẽ yêu cầu đăng nhập:
- **Username**: Tuan (hoặc username GitHub của bạn)
- **Password**: Dùng **Personal Access Token** (không phải password thường)

#### Cách tạo Personal Access Token:
1. Vào: https://github.com/settings/tokens
2. Click **Generate new token** → **Generate new token (classic)**
3. Điền:
   - **Note**: `Inventory Tracker`
   - **Expiration**: 90 days (hoặc tùy chọn)
   - **Scopes**: Tick **repo** (toàn bộ)
4. Click **Generate token**
5. **Copy token** (chỉ hiện 1 lần, lưu lại!)
6. Dùng token này làm password khi push

### Bước 4: Xác nhận

Sau khi push thành công, vào:
```
https://github.com/YOUR_USERNAME/inventory-tracker
```

Bạn sẽ thấy toàn bộ code đã được đẩy lên! 🎉

---

## 🔧 Nếu gặp lỗi

### Lỗi: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/inventory-tracker.git
```

### Lỗi: "Authentication failed"
- Đảm bảo dùng **Personal Access Token** thay vì password
- Token phải có quyền **repo**

### Lỗi: "Repository not found"
- Kiểm tra URL có đúng không
- Kiểm tra repository đã được tạo trên GitHub chưa

---

## 📚 Các lệnh Git hữu ích

```bash
# Xem trạng thái
git status

# Xem remote
git remote -v

# Xem log
git log --oneline

# Push lần sau (đã setup rồi)
git add .
git commit -m "Update: your message"
git push
```

---

## 🎉 Hoàn thành!

Sau khi push thành công, bạn có thể:
- Chia sẻ link GitHub với người khác
- Clone về máy khác: `git clone https://github.com/YOUR_USERNAME/inventory-tracker.git`
- Cập nhật code: `git add .` → `git commit -m "message"` → `git push`

---

**Chúc bạn thành công! 🚀**
