# 🚀 Hướng dẫn Cài đặt và Sử dụng

## 📦 Bước 1: Cài đặt Dependencies

### 1.1. Cài đặt Python packages
```bash
pip install pandas openpyxl pyomo
```

Hoặc dùng file requirements.txt:
```bash
pip install -r requirements.txt
```

### 1.2. Cài đặt GLPK Solver

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install -y glpk-utils
```

**Kiểm tra cài đặt thành công:**
```bash
glpsol --version
```

**Nếu không có quyền sudo**, có thể dùng các solver alternative:
- CBC solver: `sudo apt-get install coinor-cbc`
- Hoặc download binary GLPK và thêm vào PATH

---

## 🎯 Bước 2: Chuẩn bị File Excel

File Excel cần có cấu trúc với các section:

### Cấu trúc bắt buộc:

| Nghiệp vụ/Dept | KHDN | KHCN | DVKH | PGD1 | PGD2 | PGD3 |
|----------------|------|------|------|------|------|------|
| **pij (Hệ số TOI)** |      |      |      |      |      |      |
| TinDung        | 2.5  | 3.0  | 2.0  | 1.5  | 1.5  | 1.5  |
| GDV            | 1.8  | 2.2  | 1.5  | 1.2  | 1.2  | 1.2  |
| **aij (Nhân sự tối thiểu)** |      |      |      |      |      |      |
| TinDung        | 5    | 4    | 3    | 2    | 2    | 2    |
| GDV            | 3    | 3    | 2    | 1    | 1    | 1    |
| **Qij (Giới hạn tối đa)** |      |      |      |      |      |      |
| TinDung        | 15   | 12   | 10   | 8    | 8    | 8    |
| GDV            | 10   | 10   | 8    | 6    | 6    | 6    |
| **C (Tổng nhân sự)** | 100  |      |      |      |      |      |
| **Target TOI** | 150  |      |      |      |      |      |

### Lưu ý:
- Công cụ tự động phát hiện các keyword: `pij`, `aij`, `Qij`, `C`, `target`
- Có thể dùng tiếng Việt: "Hệ số TOI", "Tối thiểu", "Giới hạn", "Tổng", "Mục tiêu"
- Không cần đúng thứ tự, tool sẽ tự động tìm

---

## 🏃 Bước 3: Chạy Công cụ

### 3.1. Interactive Mode
```bash
python optimizer.py
```

Sau đó nhập:
1. Đường dẫn file Excel
2. Chọn mode (1 hoặc 2)
3. Nếu mode 2: nhập TOI target

### 3.2. Command Line Arguments

**Mode 1 - Maximize TOI:**
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1
```

**Mode 2 - Minimize nhân sự với TOI ≥ 150:**
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 2 150
```

### 3.3. Sử dụng Script Demo
```bash
chmod +x run_example.sh
./run_example.sh
```

---

## 📊 Bước 4: Xem Kết quả

### 4.1. Kết quả trên Terminal

Hiển thị:
- ✅ Tổng TOI (∑pij × xij)
- ✅ Tổng nhân sự (∑xij)
- ✅ Bảng phân bổ nhân sự theo nghiệp vụ × phòng ban
- ✅ Bảng TOI chi tiết
- ✅ Tỷ lệ sử dụng nhân sự

### 4.2. File Excel Output

File `result.xlsx` được tạo cùng thư mục với file nguồn, gồm:

**Sheet 1 - Tổng hợp:**
- Tổng TOI
- Tổng nhân sự
- Giới hạn nhân sự
- Tỷ lệ sử dụng (%)

**Sheet 2 - Phân bổ nhân sự:**
- Bảng xij theo nghiệp vụ × phòng ban
- Tổng theo hàng và cột

**Sheet 3 - TOI chi tiết:**
- Bảng pij × xij
- Tổng TOI theo từng phòng ban

**Sheet 4-6 - Input Data:**
- Hệ số TOI (pij)
- Nhân sự tối thiểu (aij)
- Giới hạn tối đa (Qij)

---

## 🧮 Mô hình Toán học

### Mode 1: Maximize TOI

**Hàm mục tiêu:**
```
Maximize: Z = ∑∑ pij × xij
              i  j
```

**Ràng buộc:**
```
1. xij ≥ aij           ∀i,j  (nhân sự tối thiểu)
2. xij ≤ Qij           ∀i,j  (giới hạn tối đa)
3. ∑∑ xij ≤ C                (tổng nhân sự)
   i j
4. xij ∈ ℤ⁺            ∀i,j  (số nguyên không âm)
```

### Mode 2: Minimize Nhân sự

**Hàm mục tiêu:**
```
Minimize: Z = ∑∑ xij
              i  j
```

**Ràng buộc:**
```
1. ∑∑ pij × xij ≥ y_target   (đạt TOI tối thiểu)
   i j
2. xij ≥ aij           ∀i,j  (nhân sự tối thiểu)
3. xij ≤ Qij           ∀i,j  (giới hạn tối đa)
4. ∑∑ xij ≤ C                (tổng nhân sự)
   i j
5. xij ∈ ℤ⁺            ∀i,j  (số nguyên không âm)
```

---

## 🔧 Troubleshooting

### ❌ Lỗi "Solver glpk not found"

**Giải pháp:**
```bash
# Cài GLPK
sudo apt-get install glpk-utils

# Hoặc dùng CBC
sudo apt-get install coinor-cbc

# Sửa code để dùng CBC (dòng 249 trong optimizer.py):
solver = SolverFactory('cbc')  # thay vì 'glpk'
```

### ❌ Lỗi "No optimal solution found"

**Nguyên nhân:**
- Ràng buộc không khả thi
- TOI target quá cao (mode 2)

**Giải pháp:**
1. Kiểm tra: `aij ≤ Qij` cho mọi i,j
2. Kiểm tra: `∑aij ≤ C`
3. Mode 2: giảm y_target

### ❌ Lỗi đọc file Excel

**Giải pháp:**
1. Đảm bảo file Excel đúng định dạng
2. Kiểm tra có các section: pij, aij, Qij
3. Kiểm tra dữ liệu là số (không có text trong ô số)

---

## 📝 Ví dụ Thực tế

### Ví dụ 1: Tối đa hóa TOI với 100 nhân sự

```bash
python optimizer.py data.xlsx 1
```

**Kết quả:**
```
Tổng TOI: 185.5
Tổng nhân sự: 98/100
Tỷ lệ sử dụng: 98.0%
```

### Ví dụ 2: Cần bao nhiêu nhân sự để đạt TOI = 180?

```bash
python optimizer.py data.xlsx 2 180
```

**Kết quả:**
```
TOI đạt được: 180.0
Tổng nhân sự tối thiểu: 92
```

---

## 🎨 Tùy chỉnh

### Thêm Nghiệp vụ Mới

Chỉ cần thêm dòng mới vào Excel trong các section pij, aij, Qij:

```
| BaoHiem  | 1.5 | 2.0 | 1.3 | 1.0 | 1.0 | 1.0 |
```

### Thêm Phòng Ban Mới

Thêm cột mới vào Excel:

```
| ... | PGD4 |
| ... | 1.5  |
| ... | 1    |
| ... | 8    |
```

Tool sẽ **tự động phát hiện** và xử lý!

---

## 📚 Tài liệu Tham khảo

- **Pyomo Documentation**: https://pyomo.readthedocs.io/
- **GLPK**: https://www.gnu.org/software/glpk/
- **Linear Programming**: https://en.wikipedia.org/wiki/Linear_programming

---

## 📞 Support

Nếu gặp vấn đề, kiểm tra:
1. ✅ Python >= 3.8
2. ✅ Các packages đã cài đầy đủ
3. ✅ GLPK solver hoạt động: `glpsol --version`
4. ✅ File Excel đúng định dạng

---

**Happy Optimizing! 🎯**

