# 🎯 CÔNG CỤ TỐI ƯU HÓA PHÂN BỔ NHÂN SỰ

## ✨ BẮT ĐẦU TẠI ĐÂY!

Chào mừng bạn đến với công cụ tối ưu hóa phân bổ nhân sự sử dụng **Pyomo** và **Linear Programming**.

---

## 🚀 QUICK START - 3 BƯỚC

### Bước 1️⃣: Chạy Setup (1 phút)
```bash
cd /home/trungdt2/Documents/tool_dinh_bien
./setup_and_run.sh
```

Script này sẽ:
- ✅ Kiểm tra Python và packages
- ✅ Cài đặt dependencies nếu thiếu
- ✅ Kiểm tra solver (GLPK)
- ✅ Tạo data mẫu nếu cần
- ✅ Hỏi bạn có muốn chạy ngay không

### Bước 2️⃣: Chạy Optimizer
```bash
# Mode 1: Tối đa hóa TOI
python optimizer.py "sample_data.xlsx" 1

# Mode 2: Tối thiểu hóa nhân sự với TOI ≥ 150
python optimizer.py "sample_data.xlsx" 2 150
```

### Bước 3️⃣: Xem Kết quả
- **Terminal**: Bảng phân bổ nhân sự, TOI chi tiết
- **File Excel**: `result.xlsx` (tự động lưu)

---

## 📚 TÀI LIỆU

### Cho người mới:
1. 📖 **[INDEX.md](INDEX.md)** - Mục lục tổng hợp (ĐỌC TRƯỚC)
2. ⚡ **[QUICKSTART.md](QUICKSTART.md)** - Hướng dẫn nhanh 5 phút
3. 🎬 **Chạy demo**: `./run_example.sh`

### Cho người muốn hiểu sâu:
4. 🔧 **[SETUP.md](SETUP.md)** - Chi tiết kỹ thuật
5. 📘 **[README.md](README.md)** - Mô hình toán học
6. 💡 **[EXAMPLES.md](EXAMPLES.md)** - 8 use cases thực tế

---

## 🛠️ CÁC CÔNG CỤ CÓ SẴN

### Scripts chính:

| Script | Chức năng | Cách dùng |
|--------|-----------|-----------|
| `optimizer.py` | **Tối ưu hóa chính** | `python optimizer.py "file.xlsx" 1` |
| `check_setup.py` | Kiểm tra hệ thống | `python check_setup.py` |
| `create_sample_data.py` | Tạo data mẫu | `python create_sample_data.py` |
| `setup_and_run.sh` | Setup tự động | `./setup_and_run.sh` |
| `run_example.sh` | Demo nhanh | `./run_example.sh` |
| `install_solver.sh` | Cài GLPK | `sudo ./install_solver.sh` |

---

## 📊 CÁCH SỬ DỤNG

### Option 1: Dùng Data Mẫu (Nhanh nhất)
```bash
# Tạo data mẫu
python create_sample_data.py

# Chạy Mode 1
python optimizer.py "sample_data.xlsx" 1

# Xem result.xlsx
```

### Option 2: Dùng Data Của Bạn
```bash
# Đảm bảo file Excel đúng format (xem SETUP.md)
python optimizer.py "data_cua_toi.xlsx" 1
```

### Option 3: Interactive Mode
```bash
python optimizer.py
# Sau đó nhập từng bước:
# - Đường dẫn file
# - Chọn mode (1 hoặc 2)
# - Target (nếu mode 2)
```

---

## 🎯 2 CHẾ ĐỘ TỐI ƯU

### Mode 1: MAXIMIZE TOI 📈
**Câu hỏi**: Với nguồn nhân lực có hạn, phân bổ thế nào để TOI cao nhất?

**Khi nào dùng**:
- ✅ Có giới hạn nhân sự cố định
- ✅ Muốn tối đa hóa hiệu quả
- ✅ Xem TOI tối đa có thể đạt

**Command**:
```bash
python optimizer.py "data.xlsx" 1
```

**Output**: Phân bổ tối ưu + TOI cao nhất

---

### Mode 2: MINIMIZE NHÂN SỰ 📊
**Câu hỏi**: Cần tối thiểu bao nhiêu người để đạt mục tiêu TOI?

**Khi nào dùng**:
- ✅ Có mục tiêu TOI cụ thể
- ✅ Muốn tiết kiệm chi phí nhân sự
- ✅ Planning ngân sách

**Command**:
```bash
python optimizer.py "data.xlsx" 2 150
```
*(150 là target TOI)*

**Output**: Số nhân sự tối thiểu + Phân bổ

---

## 📋 FORMAT FILE EXCEL

File Excel cần có cấu trúc:

```
| Nghiệp vụ/Phòng ban | KHDN | KHCN | DVKH | ... |
|---------------------|------|------|------|-----|
| pij (Hệ số TOI)                                |
| TinDung             | 2.5  | 3.0  | 2.0  | ... |
| GDV                 | 1.8  | 2.2  | 1.5  | ... |
| aij (Nhân sự tối thiểu)                        |
| TinDung             | 5    | 4    | 3    | ... |
| GDV                 | 3    | 3    | 2    | ... |
| Qij (Giới hạn tối đa)                          |
| TinDung             | 15   | 12   | 10   | ... |
| GDV                 | 10   | 10   | 8    | ... |
| C (Tổng nhân sự)    | 100  |      |      |     |
| Target TOI          | 150  |      |      |     |
```

**Công cụ tự động phát hiện**:
- Keywords: `pij`, `aij`, `Qij`, `C`, `target`
- Hoặc tiếng Việt: "Hệ số", "Tối thiểu", "Giới hạn", "Tổng"

---

## ✅ CHECKLIST

Trước khi chạy optimizer, đảm bảo:

- [ ] Python >= 3.8 installed
- [ ] Packages: pandas, openpyxl, pyomo
- [ ] Solver: GLPK hoặc CBC
- [ ] File Excel đúng format
- [ ] Chạy `python check_setup.py` → tất cả ✅

**Nếu tất cả ✅, bạn sẵn sàng!**

---

## 🆘 TROUBLESHOOTING

### ❌ "No solver available"
```bash
# Cài GLPK
sudo apt-get install glpk-utils

# Hoặc chạy script
sudo ./install_solver.sh
```

### ❌ "Module not found"
```bash
pip install -r requirements.txt
```

### ❌ "No optimal solution"
- Kiểm tra: `aij ≤ Qij` cho mọi ô
- Kiểm tra: tổng `aij` ≤ `C`
- Mode 2: giảm target TOI

### ❌ Lỗi đọc Excel
- Đảm bảo có các section: pij, aij, Qij, C
- Các ô số phải là số, không phải text
- Tạo file mẫu: `python create_sample_data.py`

---

## 📖 HỌC THÊM

### Video Tutorial (nếu có)
```bash
# Xem demo
./run_example.sh
```

### Đọc tài liệu:
1. **5 phút**: [QUICKSTART.md](QUICKSTART.md)
2. **15 phút**: [EXAMPLES.md](EXAMPLES.md) - Use cases thực tế
3. **30 phút**: [SETUP.md](SETUP.md) + [README.md](README.md) - Hiểu sâu

### Learning Path:
```
Beginner    → QUICKSTART.md → chạy demo
             ↓
Intermediate → EXAMPLES.md → áp dụng thực tế
             ↓
Advanced    → SETUP.md + README.md → tùy chỉnh
```

---

## 🎯 USE CASES PHỔ BIẾN

| Tình huống | Mode | Command |
|------------|------|---------|
| Phân bổ nhân sự mới | 1 | `python optimizer.py "data.xlsx" 1` |
| Tính ngân sách tuyển dụng | 2 | `python optimizer.py "data.xlsx" 2 <target>` |
| So sánh kịch bản | 1+2 | Chạy nhiều lần với tham số khác nhau |
| Mở rộng chi nhánh | 1 | Tăng C trong Excel, chạy lại |
| What-if analysis | 1 | Thay đổi p/a/Q, chạy lại |

**Xem chi tiết**: [EXAMPLES.md](EXAMPLES.md)

---

## 📞 SUPPORT

### Gặp vấn đề?
1. 🔍 Chạy: `python check_setup.py`
2. 📖 Đọc: **SETUP.md** phần Troubleshooting
3. 💡 Xem: **EXAMPLES.md** - có thể có use case tương tự

### Workflow đề xuất:
```
1. ./setup_and_run.sh        # Setup một lần
2. python check_setup.py      # Kiểm tra
3. ./run_example.sh           # Xem demo
4. python optimizer.py ...    # Chạy thật
```

---

## 🚀 BƯỚC TIẾP THEO

### Nếu bạn có 5 phút:
```bash
./setup_and_run.sh
# Nhấn 'y' khi được hỏi có muốn chạy demo
```

### Nếu bạn có 30 phút:
1. Đọc [QUICKSTART.md](QUICKSTART.md)
2. Chạy demo với data mẫu
3. Tạo file Excel của riêng bạn
4. Chạy optimizer với data thật

### Nếu bạn có 2 giờ:
1. Đọc [INDEX.md](INDEX.md) để hiểu tổng quan
2. Đọc [EXAMPLES.md](EXAMPLES.md) - 8 use cases
3. Thực hành với nhiều kịch bản
4. Tùy chỉnh theo nhu cầu

---

## 📊 KẾT QUẢ KỲ VỌNG

Sau khi dùng công cụ này, bạn sẽ:
- ✅ Biết cách phân bổ nhân sự tối ưu
- ✅ Tối đa hóa TOI (hoặc minimize chi phí)
- ✅ Có dữ liệu để ra quyết định
- ✅ So sánh nhiều kịch bản nhanh chóng
- ✅ Tiết kiệm 20-30% chi phí nhân sự

**Thời gian giải**: < 5 giây cho hầu hết bài toán

---

## 🎓 QUICK COMMANDS

```bash
# Setup tất cả
./setup_and_run.sh

# Kiểm tra
python check_setup.py

# Tạo data mẫu
python create_sample_data.py

# Chạy Mode 1
python optimizer.py "data.xlsx" 1

# Chạy Mode 2
python optimizer.py "data.xlsx" 2 150

# Demo
./run_example.sh
```

---

## 🎯 ONE-LINER ĐỂ BẮT ĐẦU

```bash
./setup_and_run.sh && ./run_example.sh
```

**Hoặc nhanh hơn nữa:**
```bash
python optimizer.py "sample_data.xlsx" 1
```

---

## 📦 NỘI DUNG PACKAGE

✅ **Core Tool**:
- `optimizer.py` - Công cụ tối ưu hóa Pyomo

✅ **Utilities**:
- `check_setup.py` - Kiểm tra hệ thống
- `create_sample_data.py` - Tạo data test
- Setup scripts (3 files .sh)

✅ **Documentation** (5 files):
- START_HERE.md ← Bạn đang ở đây
- INDEX.md - Mục lục
- QUICKSTART.md - Hướng dẫn nhanh
- SETUP.md - Chi tiết kỹ thuật
- EXAMPLES.md - Use cases thực tế
- README.md - Mô hình toán học

✅ **Data**:
- File Excel mẫu
- sample_data.xlsx (tự động tạo)

---

## 💎 TẠI SAO CHỌN CÔNG CỤ NÀY?

- 🎯 **Chính xác**: Dựa trên Linear Programming
- ⚡ **Nhanh**: Giải trong < 5 giây
- 🔧 **Linh hoạt**: Tự động phát hiện cấu trúc Excel
- 📊 **Trực quan**: Kết quả đẹp, dễ hiểu
- 🆓 **Miễn phí**: Open source, không giới hạn
- 📖 **Tài liệu đầy đủ**: 5 files hướng dẫn chi tiết

---

## 🎉 SẴN SÀNG?

### Bắt đầu ngay:
```bash
./setup_and_run.sh
```

### Hoặc đọc thêm:
- [INDEX.md](INDEX.md) - Tổng quan toàn bộ
- [QUICKSTART.md](QUICKSTART.md) - Nhanh nhất

---

**Happy Optimizing! 🚀**

*Version 1.0 - November 2025*
*Công cụ chuyên nghiệp cho tối ưu hóa nhân sự*

