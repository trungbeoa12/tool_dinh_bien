# 🎯 Công cụ Tối ưu hóa Phân bổ Nhân sự

Công cụ Python chuyên nghiệp sử dụng **Pyomo** để giải bài toán tối ưu hóa phân bổ nhân sự với 2 chế độ:

- **Mode 1** 📈: Maximize TOI với ràng buộc nhân sự
- **Mode 2** 📊: Minimize nhân sự với TOI ≥ target

> **Tính năng nổi bật**: Tự động phát hiện cấu trúc Excel, hỗ trợ nhiều solver, xuất kết quả đẹp

---

## 🚀 Quick Start

```bash
# 1. Kiểm tra môi trường
python check_setup.py

# 2. Nếu thiếu solver, cài đặt GLPK
sudo ./install_solver.sh

# 3. Tạo data mẫu (nếu chưa có)
python create_sample_data.py

# 4. Chạy optimizer
python optimizer.py "sample_data.xlsx" 1
```

📖 **Xem thêm**: [QUICKSTART.md](QUICKSTART.md) | [SETUP.md](SETUP.md)

## Cài đặt

### 1. Cài đặt Python packages
```bash
pip install -r requirements.txt
```

### 2. Cài đặt GLPK solver

#### Ubuntu/Debian:
```bash
sudo apt-get install glpk-utils
```

#### macOS:
```bash
brew install glpk
```

#### Windows:
Tải và cài đặt từ: https://sourceforge.net/projects/winglpk/

## Cấu trúc File Excel đầu vào

File Excel cần có cấu trúc như sau:

```
| Nghiệp vụ | KHDN | KHCN | DVKH | PGD1 | PGD2 | PGD3 |
|-----------|------|------|------|------|------|------|
| pij (Hệ số TOI)                                     |
| TinDung   | 2.5  | 3.0  | 2.0  | 1.5  | 1.5  | 1.5  |
| GDV       | 1.8  | 2.2  | 1.5  | 1.2  | 1.2  | 1.2  |
|-----------|------|------|------|------|------|------|
| aij (Nhân sự tối thiểu)                             |
| TinDung   | 5    | 4    | 3    | 2    | 2    | 2    |
| GDV       | 3    | 3    | 2    | 1    | 1    | 1    |
|-----------|------|------|------|------|------|------|
| Qij (Giới hạn tối đa)                               |
| TinDung   | 15   | 12   | 10   | 8    | 8    | 8    |
| GDV       | 10   | 10   | 8    | 6    | 6    | 6    |
|-----------|------|------|------|------|------|------|
| C (Tổng nhân sự) | 100  |      |      |      |      |
| Target           | 150  |      |      |      |      |
```

## Sử dụng

### Cách 1: Chạy trực tiếp (interactive)
```bash
python optimizer.py
```
Sau đó nhập:
- Đường dẫn file Excel
- Chọn mode (1 hoặc 2)
- Nếu mode 2: nhập TOI target (hoặc Enter để dùng giá trị từ Excel)

### Cách 2: Chạy với tham số dòng lệnh

**Mode 1 - Maximize TOI:**
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1
```

**Mode 2 - Minimize nhân sự với TOI ≥ 200:**
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 2 200
```

## Kết quả

### Terminal Output
Hiển thị:
- Tổng TOI (∑pij × xij)
- Tổng nhân sự (∑xij)
- Bảng phân bổ nhân sự theo nghiệp vụ × phòng ban
- Bảng TOI chi tiết

### File Excel Output
Tạo file `result.xlsx` cùng thư mục với file nguồn, bao gồm:
- **Tổng hợp**: Các chỉ số tổng quan
- **Phân bổ nhân sự**: Bảng xij
- **TOI chi tiết**: Bảng pij × xij
- **Input sheets**: Dữ liệu đầu vào (pij, aij, Qij)

## Mô hình Toán học

### Mode 1: Maximize TOI

**Hàm mục tiêu:**
```
Maximize: ∑∑ pij × xij
          i j
```

**Ràng buộc:**
```
xij ≥ aij                    (nhân sự tối thiểu)
xij ≤ Qij                    (giới hạn tối đa)
∑∑ xij ≤ C                   (tổng nhân sự)
i j
xij ∈ ℤ⁺                     (số nguyên không âm)
```

### Mode 2: Minimize Nhân sự

**Hàm mục tiêu:**
```
Minimize: ∑∑ xij
          i j
```

**Ràng buộc:**
```
∑∑ pij × xij ≥ y_target     (đạt TOI tối thiểu)
i j
xij ≥ aij                    (nhân sự tối thiểu)
xij ≤ Qij                    (giới hạn tối đa)
∑∑ xij ≤ C                   (tổng nhân sự)
i j
xij ∈ ℤ⁺                     (số nguyên không âm)
```

## Giải thích Biến và Tham số

- **i**: Chỉ số nghiệp vụ (TinDung, GDV, ...)
- **j**: Chỉ số phòng ban (KHDN, KHCN, DVKH, PGD1, PGD2, PGD3, ...)
- **xij**: Số nhân sự phân bổ cho nghiệp vụ i tại phòng ban j (biến quyết định)
- **pij**: Hệ số TOI của nghiệp vụ i tại phòng ban j
- **aij**: Nhân sự tối thiểu cho nghiệp vụ i tại phòng ban j
- **Qij**: Giới hạn tối đa nhân sự cho nghiệp vụ i tại phòng ban j
- **C**: Tổng nhân sự toàn hệ thống
- **y_target**: Ngưỡng TOI mục tiêu (cho mode 2)

## Ví dụ

```bash
# Ví dụ 1: Tối đa hóa TOI
python optimizer.py "data.xlsx" 1

# Ví dụ 2: Tối thiểu hóa nhân sự với TOI >= 180
python optimizer.py "data.xlsx" 2 180

# Ví dụ 3: Interactive mode
python optimizer.py
```

## Troubleshooting

### Lỗi "Solver glpk not found"
- Đảm bảo đã cài đặt GLPK solver (xem phần Cài đặt)
- Kiểm tra: `glpsol --version`

### Lỗi "No optimal solution found"
- Kiểm tra ràng buộc có khả thi không (aij ≤ Qij, ∑aij ≤ C)
- Với mode 2: giảm y_target nếu quá cao

### Lỗi đọc file Excel
- Đảm bảo file Excel đúng định dạng
- Kiểm tra tên cột và sheet
- Công cụ tự động phát hiện các keyword: "pij", "aij", "Qij", "C", "target"

## Tùy chỉnh

Để thêm nghiệp vụ hoặc phòng ban mới, chỉ cần cập nhật file Excel với:
- Thêm dòng nghiệp vụ mới vào các section pij, aij, Qij
- Thêm cột phòng ban mới
- Công cụ sẽ tự động phát hiện và xử lý

## License

MIT License


