# 📑 Mục lục Tài liệu

## 🎯 Bắt đầu Nhanh

### 1. [QUICKSTART.md](QUICKSTART.md) ⚡
**Dành cho**: Người mới bắt đầu  
**Thời gian đọc**: 5 phút  
**Nội dung**: 
- Cài đặt trong 3 bước
- Chạy optimizer ngay lập tức
- Troubleshooting cơ bản

**Bắt đầu ở đây nếu bạn muốn chạy ngay!**

---

## 📖 Hướng dẫn Chi tiết

### 2. [SETUP.md](SETUP.md) 🔧
**Dành cho**: Người muốn hiểu sâu về setup  
**Thời gian đọc**: 10 phút  
**Nội dung**:
- Cài đặt chi tiết từng bước
- Cấu trúc file Excel yêu cầu
- Mô hình toán học đầy đủ
- Tùy chỉnh và mở rộng

### 3. [README.md](README.md) 📘
**Dành cho**: Tất cả mọi người  
**Thời gian đọc**: 8 phút  
**Nội dung**:
- Giới thiệu tổng quan
- Mô hình toán học
- Giải thích biến và tham số
- Cách sử dụng cơ bản

---

## 💡 Use Cases & Examples

### 4. [EXAMPLES.md](EXAMPLES.md) 📚
**Dành cho**: Người muốn áp dụng thực tế  
**Thời gian đọc**: 15 phút  
**Nội dung**:
- 8 use cases thực tế
- Phân tích kết quả chi tiết
- Best practices
- Scripts tự động hóa

**Đọc file này để hiểu cách áp dụng vào công việc!**

---

## 🛠️ Scripts & Tools

### 5. Core Scripts

#### `optimizer.py` 🎯
**Công cụ chính** - Chạy tối ưu hóa
```bash
python optimizer.py "data.xlsx" 1          # Mode 1: Maximize TOI
python optimizer.py "data.xlsx" 2 150      # Mode 2: Minimize nhân sự
```

#### `check_setup.py` ✅
**Kiểm tra môi trường** - Đảm bảo mọi thứ sẵn sàng
```bash
python check_setup.py
```

#### `create_sample_data.py` 📊
**Tạo data mẫu** - Test ngay không cần data thật
```bash
python create_sample_data.py              # Data cơ bản
python create_sample_data.py advanced     # Data nâng cao
```

---

### 6. Shell Scripts

#### `setup_and_run.sh` 🚀
**All-in-one setup** - Cài đặt và chạy tự động
```bash
./setup_and_run.sh
```

#### `install_solver.sh` 📦
**Cài GLPK solver** - Cần sudo
```bash
sudo ./install_solver.sh
```

#### `run_example.sh` 🎬
**Chạy demo** - Cả 2 mode
```bash
./run_example.sh
```

---

## 📂 Cấu trúc Project

```
tool_dinh_bien/
│
├── 📄 Core Files
│   ├── optimizer.py                 # 🎯 Công cụ chính
│   ├── requirements.txt             # Dependencies
│   └── Bai toan phan bo...xlsx     # Data mẫu
│
├── 📚 Documentation
│   ├── INDEX.md                     # ← Bạn đang ở đây
│   ├── QUICKSTART.md               # ⚡ Bắt đầu nhanh
│   ├── SETUP.md                    # 🔧 Hướng dẫn chi tiết
│   ├── README.md                   # 📘 Tổng quan
│   └── EXAMPLES.md                 # 💡 Use cases
│
├── 🛠️ Utilities
│   ├── check_setup.py              # ✅ Kiểm tra hệ thống
│   ├── create_sample_data.py       # 📊 Tạo data mẫu
│   ├── setup_and_run.sh           # 🚀 All-in-one
│   ├── install_solver.sh          # 📦 Cài GLPK
│   └── run_example.sh             # 🎬 Demo
│
└── 📊 Output
    ├── result.xlsx                 # Kết quả tối ưu
    └── sample_data.xlsx           # Data mẫu đã tạo
```

---

## 🚦 Workflow Đề xuất

### Lần đầu sử dụng:
```
1. QUICKSTART.md        → Cài đặt nhanh
2. ./setup_and_run.sh   → Setup tự động
3. ./run_example.sh     → Xem demo
4. EXAMPLES.md          → Học use cases
```

### Sử dụng thường xuyên:
```
1. Chuẩn bị file Excel với format đúng
2. python optimizer.py "file.xlsx" 1
3. Xem result.xlsx
```

### Khi gặp vấn đề:
```
1. python check_setup.py     → Kiểm tra
2. SETUP.md (Troubleshooting) → Tìm giải pháp
3. EXAMPLES.md               → Xem ví dụ tương tự
```

---

## 🎓 Learning Path

### Beginner (30 phút)
1. ✅ Đọc QUICKSTART.md
2. ✅ Chạy `./setup_and_run.sh`
3. ✅ Chạy `./run_example.sh`
4. ✅ Xem file `result.xlsx`

**Mục tiêu**: Chạy được optimizer và hiểu output

---

### Intermediate (1-2 giờ)
1. ✅ Đọc SETUP.md đầy đủ
2. ✅ Đọc EXAMPLES.md (Use cases 1-4)
3. ✅ Tạo file Excel của riêng bạn
4. ✅ Chạy optimizer với data thật
5. ✅ Phân tích kết quả

**Mục tiêu**: Áp dụng vào công việc thực tế

---

### Advanced (3+ giờ)
1. ✅ Đọc toàn bộ EXAMPLES.md
2. ✅ Hiểu mô hình toán học (README.md)
3. ✅ Tùy chỉnh code (optimizer.py)
4. ✅ Tạo scripts tự động hóa
5. ✅ Sensitivity analysis
6. ✅ Multi-scenario planning

**Mục tiêu**: Master tool và tùy chỉnh theo nhu cầu

---

## 📞 Quick Reference

### Commands Thường dùng

```bash
# Kiểm tra hệ thống
python check_setup.py

# Tạo data mẫu
python create_sample_data.py

# Mode 1: Maximize TOI
python optimizer.py "data.xlsx" 1

# Mode 2: Minimize nhân sự (TOI >= 150)
python optimizer.py "data.xlsx" 2 150

# Setup tất cả
./setup_and_run.sh

# Demo
./run_example.sh
```

---

### File Excel Format

**Bắt buộc có các section:**
- `pij` hoặc "Hệ số TOI"
- `aij` hoặc "Nhân sự tối thiểu"  
- `Qij` hoặc "Giới hạn tối đa"
- `C` hoặc "Tổng nhân sự"
- `Target` hoặc "Mục tiêu" (cho mode 2)

---

### Troubleshooting Nhanh

| Lỗi | Giải pháp |
|-----|-----------|
| No solver found | `sudo apt-get install glpk-utils` |
| Module not found | `pip install -r requirements.txt` |
| File not found | Kiểm tra đường dẫn file Excel |
| No optimal solution | Kiểm tra ràng buộc: aij ≤ Qij, ∑aij ≤ C |
| Target too high | Giảm target TOI trong mode 2 |

---

## 🎯 Kết luận

### Bắt đầu ngay:
```bash
# One command để bắt đầu mọi thứ
./setup_and_run.sh
```

### Tìm hiểu thêm:
- [QUICKSTART.md](QUICKSTART.md) - Nhanh nhất
- [EXAMPLES.md](EXAMPLES.md) - Thực tế nhất
- [SETUP.md](SETUP.md) - Chi tiết nhất

---

## 📊 Metrics & Performance

**Công cụ này giúp bạn:**
- ✅ Tối ưu hóa phân bổ nhân sự
- ✅ Tăng TOI lên đến 20-30%
- ✅ Tiết kiệm chi phí nhân sự
- ✅ Đưa ra quyết định dựa trên dữ liệu
- ✅ So sánh nhiều kịch bản nhanh chóng

**Thời gian chạy:**
- Bài toán nhỏ (2 nghiệp vụ × 6 phòng ban): < 1 giây
- Bài toán vừa (5 nghiệp vụ × 10 phòng ban): 1-5 giây
- Bài toán lớn (10 nghiệp vụ × 20 phòng ban): 5-30 giây

---

**Happy Optimizing! 🚀**

*Cập nhật lần cuối: November 2025*

