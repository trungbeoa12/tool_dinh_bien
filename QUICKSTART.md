# ⚡ QUICKSTART - Hướng dẫn Nhanh

## 🚀 Cài đặt trong 3 bước

### Bước 1: Cài Python packages (đã có ✅)
```bash
pip install pandas openpyxl pyomo
```

### Bước 2: Cài GLPK Solver
```bash
# Cách 1: Dùng script tự động
chmod +x install_solver.sh
sudo ./install_solver.sh

# Cách 2: Cài thủ công
sudo apt-get update
sudo apt-get install -y glpk-utils
```

### Bước 3: Kiểm tra
```bash
python check_setup.py
```

---

## 🎯 Chạy Optimizer

### Mode 1: Tối đa hóa TOI
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1
```

**Kết quả**: Phân bổ nhân sự để đạt TOI cao nhất với giới hạn nhân sự C

### Mode 2: Tối thiểu hóa nhân sự
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 2 150
```

**Kết quả**: Số nhân sự tối thiểu cần thiết để đạt TOI ≥ 150

---

## 📊 Kết quả

### Terminal Output
```
============================================================
                    KẾT QUẢ TỐI ƯU
============================================================

Giá trị mục tiêu:                         185.50
Tổng TOI (∑pij*xij):                      185.50
Tổng nhân sự (∑xij):                          98
Giới hạn nhân sự (C):                        100
Tỷ lệ sử dụng:                              98.0%

BẢNG PHÂN BỔ NHÂN SỰ (xij)
------------------------------------------------------------
Nghiệp vụ            KHDN      KHCN      DVKH      PGD1...
TinDung                15        12        10         8...
GDV                    10        10         8         6...
```

### File Excel: `result.xlsx`
- ✅ Sheet "Tổng hợp": Các chỉ số tổng quan
- ✅ Sheet "Phân bổ nhân sự": Bảng xij chi tiết
- ✅ Sheet "TOI chi tiết": Bảng TOI theo phòng ban
- ✅ Input data: Dữ liệu đầu vào

---

## 🔧 Troubleshooting

### ❌ "No solver available"
```bash
# Cài GLPK
sudo apt-get install glpk-utils

# Hoặc CBC
sudo apt-get install coinor-cbc
```

### ❌ "No optimal solution"
- Kiểm tra ràng buộc có khả thi: `aij ≤ Qij` và `∑aij ≤ C`
- Mode 2: giảm target TOI nếu quá cao

### ❌ Lỗi đọc Excel
- Đảm bảo file có các section: `pij`, `aij`, `Qij`, `C`, `target`
- Các ô số phải là số, không phải text

---

## 📝 Ví dụ Nhanh

```bash
# Interactive mode - nhập từng bước
python optimizer.py

# Mode 1 - File Excel khác
python optimizer.py "data_jan_2024.xlsx" 1

# Mode 2 - Target TOI = 200
python optimizer.py "data_jan_2024.xlsx" 2 200

# Chạy script demo (cả 2 mode)
chmod +x run_example.sh
./run_example.sh
```

---

## 📚 Tài liệu đầy đủ

- **SETUP.md**: Hướng dẫn chi tiết cài đặt và cấu trúc file
- **README.md**: Mô tả mô hình toán học và giải thích biến

---

## ✅ Checklist

- [ ] Python >= 3.8
- [ ] Packages: pandas, openpyxl, pyomo
- [ ] Solver: GLPK hoặc CBC
- [ ] File Excel đúng format
- [ ] Chạy `python check_setup.py` → tất cả ✅

**Khi tất cả ✅, bạn có thể bắt đầu tối ưu hóa!** 🎯

---

💡 **Tips**:
- Chạy `python check_setup.py` trước khi optimize
- Dùng Mode 1 để biết TOI tối đa có thể đạt
- Dùng Mode 2 để biết cần bao nhiêu nhân sự cho mục tiêu cụ thể
- Kết quả lưu tự động vào `result.xlsx` cùng thư mục

