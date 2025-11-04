# 🚀 CHEATSHEET - Các Lệnh Quan Trọng

## ⚡ SETUP (Chạy 1 lần đầu tiên)

```bash
# Cài đặt GLPK solver (cần quyền sudo)
sudo apt-get update
sudo apt-get install -y glpk-utils

# Hoặc dùng script
sudo ./install_solver.sh

# Kiểm tra đã cài thành công chưa
glpsol --version
```

---

## 🎯 CHẠY OPTIMIZER

### Mode 1: Maximize TOI
```bash
python optimizer.py "sample_data.xlsx" 1
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1
```

### Mode 2: Minimize nhân sự (TOI ≥ 150)
```bash
python optimizer.py "sample_data.xlsx" 2 150
```

### Interactive Mode
```bash
python optimizer.py
```

---

## 📊 TẠO FILE DỮ LIỆU

```bash
# Tạo file mẫu cơ bản
python create_sample_data.py

# Tạo file mẫu nâng cao
python create_sample_data.py advanced
```

---

## ✅ KIỂM TRA

```bash
# Kiểm tra toàn bộ hệ thống
python check_setup.py

# Chạy demo
./run_example.sh

# Setup tự động (all-in-one)
./setup_and_run.sh
```

---

## 📂 CẤU TRÚC FILE EXCEL

```
| Nghiệp vụ/PB    | KHDN | KHCN | DVKH | PGD1 |
|-----------------|------|------|------|------|
| pij (Hệ số TOI) |      |      |      |      |
| TinDung         | 2.5  | 3.0  | 2.0  | 1.5  |
| GDV             | 1.8  | 2.2  | 1.5  | 1.2  |
|-----------------|------|------|------|------|
| aij (NS min)    |      |      |      |      |
| TinDung         | 5    | 4    | 3    | 2    |
| GDV             | 3    | 3    | 2    | 1    |
|-----------------|------|------|------|------|
| Qij (Giới hạn)  |      |      |      |      |
| TinDung         | 15   | 12   | 10   | 8    |
| GDV             | 10   | 10   | 8    | 6    |
|-----------------|------|------|------|------|
| C (Tổng NS)     | 100  |      |      |      |
| Target TOI      | 150  |      |      |      |
```

---

## 🔧 TROUBLESHOOTING

### Lỗi "No solver available"
```bash
sudo apt-get install glpk-utils
```

### Lỗi "Module not found"
```bash
pip install pandas openpyxl pyomo
# hoặc
pip install -r requirements.txt
```

### Lỗi "No optimal solution"
- Kiểm tra: aij ≤ Qij
- Kiểm tra: Σaij ≤ C
- Giảm target TOI (nếu mode 2)

---

## 📖 XEM TÀI LIỆU

```bash
cat START_HERE.md       # Bắt đầu
cat QUICKSTART.md       # Nhanh 5 phút
cat EXAMPLES.md         # Use cases
cat HUONG_DAN_NHAP_LIEU.md  # Nhập liệu
```

---

## 📊 KẾT QUẢ

### Terminal Output
- Tổng TOI
- Tổng nhân sự
- Bảng phân bổ (xij)
- Bảng TOI chi tiết

### File Excel
- **result.xlsx** (tự động lưu)
  - Sheet "Tổng hợp"
  - Sheet "Phân bổ nhân sự"
  - Sheet "TOI chi tiết"

---

## 💡 TIPS

```bash
# Xem file Excel trong terminal
python -c "import pandas as pd; print(pd.read_excel('sample_data.xlsx', header=None))"

# List các file
ls *.xlsx

# Xóa file kết quả cũ
rm result.xlsx
```

---

## 🎯 WORKFLOW CHUẨN

```bash
# 1. Kiểm tra setup
python check_setup.py

# 2. Tạo/Chỉnh sửa file Excel
# (dùng LibreOffice hoặc Excel)

# 3. Chạy optimizer
python optimizer.py "file.xlsx" 1

# 4. Xem kết quả
# - Terminal: Đọc output
# - File: Mở result.xlsx
```

---

**Lưu file này để tra cứu nhanh!** 📌


