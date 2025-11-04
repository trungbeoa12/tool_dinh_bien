# 📚 Ví dụ Thực tế - Use Cases

## 🎯 Use Case 1: Tối đa hóa Hiệu quả với Nguồn lực Cố định

**Tình huống**: Chi nhánh có tối đa 100 nhân sự. Muốn biết cách phân bổ để đạt TOI cao nhất.

### Chạy optimizer:
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1
```

### Kết quả mẫu:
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
Nghiệp vụ            KHDN      KHCN      DVKH      PGD1      PGD2      PGD3      Tổng
TinDung                15        12        10         8         8         8        61
GDV                     8         9         8         6         3         3        37
------------------------------------------------------------
Tổng                   23        21        18        14        11        11        98
```

### Phân tích:
- ✅ Đạt TOI = 185.5 (cao nhất có thể)
- ✅ Sử dụng 98/100 nhân sự (98%)
- ✅ Ưu tiên TinDung (hệ số TOI cao)
- ✅ Tập trung vào KHDN, KHCN (phòng ban có p cao)

### Quyết định:
→ **Phân bổ theo bảng trên để tối đa hóa hiệu quả**

---

## 📊 Use Case 2: Tính Nhân sự Tối thiểu cho Mục tiêu Kinh doanh

**Tình huống**: Cần đạt TOI = 150 trong quý tới. Muốn biết cần tối thiểu bao nhiêu nhân sự.

### Chạy optimizer:
```bash
python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 2 150
```

### Kết quả mẫu:
```
============================================================
                    KẾT QUẢ TỐI ƯU
============================================================

Giá trị mục tiêu:                             75
Tổng TOI (∑pij*xij):                       150.2
Tổng nhân sự (∑xij):                          75
Giới hạn nhân sự (C):                        100
Tỷ lệ sử dụng:                              75.0%

BẢNG PHÂN BỔ NHÂN SỰ (xij)
------------------------------------------------------------
Nghiệp vụ            KHDN      KHCN      DVKH      PGD1      PGD2      PGD3      Tổng
TinDung                15        12         8         5         2         2        44
GDV                     8         9         5         3         3         3        31
------------------------------------------------------------
Tổng                   23        21        13         8         5         5        75
```

### Phân tích:
- ✅ Đạt TOI = 150.2 (≥ 150 yêu cầu)
- ✅ Chỉ cần 75 nhân sự (tiết kiệm 25 so với giới hạn)
- ✅ Vẫn đảm bảo nhân sự tối thiểu cho mỗi nghiệp vụ

### Quyết định:
→ **Cần tuyển/phân bổ 75 nhân sự để đạt mục tiêu**
→ **Tiết kiệm chi phí nhân sự so với tối đa**

---

## 🔍 Use Case 3: So sánh Kịch bản

**Tình huống**: So sánh hiệu quả của nhiều mục tiêu TOI khác nhau.

### Kịch bản A: TOI = 120
```bash
python optimizer.py "data.xlsx" 2 120
# Kết quả: 58 nhân sự
```

### Kịch bản B: TOI = 150
```bash
python optimizer.py "data.xlsx" 2 150
# Kết quả: 75 nhân sự
```

### Kịch bản C: TOI = 180
```bash
python optimizer.py "data.xlsx" 2 180
# Kết quả: 95 nhân sự
```

### Phân tích:
| TOI Target | Nhân sự cần | Chi phí/người | Tổng chi phí | TOI/người |
|------------|-------------|---------------|--------------|-----------|
| 120        | 58          | 50M          | 2,900M       | 2.07      |
| 150        | 75          | 50M          | 3,750M       | 2.00      |
| 180        | 95          | 50M          | 4,750M       | 1.89      |

### Quyết định:
→ **Kịch bản B (TOI=150) cân bằng giữa hiệu quả và chi phí**

---

## 📈 Use Case 4: Tăng trưởng Từng bước

**Tình huống**: Mở rộng dần, muốn biết nên tuyển thêm cho phòng ban nào trước.

### Bước 1: Hiện tại (C=100)
```bash
python optimizer.py "data.xlsx" 1
# TOI = 185.5 với 98 nhân sự
```

### Bước 2: Mở rộng (+20 nhân sự, C=120)
Sửa C trong Excel từ 100 → 120:
```bash
python optimizer.py "data.xlsx" 1
# TOI = 220.8 với 118 nhân sự
```

### So sánh:
- Tăng 20 nhân sự → TOI tăng 35.3 (19% tăng trưởng)
- ROI = 35.3 / 20 = 1.77 TOI/người

### Phân tích chi tiết:
```
Phòng ban nào được tuyển thêm?
- KHDN: +5 người (từ 23 → 28)
- KHCN: +0 người (đã max)
- DVKH: +7 người (từ 18 → 25)
- PGD1: +4 người (từ 14 → 18)
- PGD2: +2 người
- PGD3: +2 người
```

### Quyết định:
→ **Ưu tiên tuyển cho DVKH (+7), KHDN (+5), PGD1 (+4)**

---

## 💡 Use Case 5: Điều chỉnh Ràng buộc

**Tình huống**: Một số phòng ban khó tuyển người, cần giảm yêu cầu tối thiểu.

### Trước khi điều chỉnh:
```
aij (Nhân sự tối thiểu):
TinDung - KHDN: 5 → Khó tuyển!
```

### Sau khi điều chỉnh (giảm xuống 3):
```bash
# Sửa aij trong Excel: KHDN TinDung từ 5 → 3
python optimizer.py "data.xlsx" 1
```

### Kết quả:
- Bài toán dễ giải hơn
- Có thể phân bổ linh hoạt hơn
- TOI vẫn đạt mức cao

---

## 🎯 Use Case 6: Phân tích What-If

**Tình huống**: Nếu hệ số TOI của GDV tăng lên, có nên đầu tư thêm không?

### Kịch bản gốc:
```
GDV - KHDN: p = 1.8
Kết quả: TOI = 185.5, GDV được phân 37 người
```

### Kịch bản mới (tăng p lên 2.5):
```bash
# Sửa pij trong Excel: GDV-KHDN từ 1.8 → 2.5
python optimizer.py "data.xlsx" 1
# Kết quả: TOI = 198.3, GDV được phân 45 người
```

### Phân tích:
- TOI tăng 12.8 (6.9% improvement)
- GDV nhận thêm 8 người
- **Đáng để đầu tư nếu có thể cải thiện hệ số p**

---

## 🚀 Use Case 7: Tối ưu hóa Multi-Branch

**Tình huống**: Có 3 chi nhánh, mỗi chi nhánh có file riêng.

### Script tự động:
```bash
#!/bin/bash
# optimize_all_branches.sh

for branch in CN1 CN2 CN3; do
    echo "Tối ưu hóa $branch..."
    python optimizer.py "data_${branch}.xlsx" 1
    mv result.xlsx "result_${branch}.xlsx"
done

echo "Hoàn thành tất cả chi nhánh!"
```

### Chạy:
```bash
chmod +x optimize_all_branches.sh
./optimize_all_branches.sh
```

### Kết quả:
- `result_CN1.xlsx`: TOI = 185.5, nhân sự = 98
- `result_CN2.xlsx`: TOI = 192.3, nhân sự = 95  
- `result_CN3.xlsx`: TOI = 178.9, nhân sự = 99

### Quyết định:
→ **CN2 hiệu quả nhất (TOI cao nhất với ít nhân sự nhất)**
→ **Học hỏi cách phân bổ của CN2 để áp dụng cho các CN khác**

---

## 📊 Use Case 8: Sensitivity Analysis

**Tình huống**: Xem TOI thay đổi như thế nào khi tăng dần nhân sự.

### Script phân tích:
```python
# sensitivity_analysis.py
import subprocess
import pandas as pd

results = []
for C in range(50, 110, 10):
    # Sửa C trong Excel
    # ... (code sửa file)
    
    # Chạy optimizer
    subprocess.run(['python', 'optimizer.py', 'data.xlsx', '1'])
    
    # Đọc kết quả
    # ... (code đọc result.xlsx)
    
    results.append({'C': C, 'TOI': toi})

# Vẽ biểu đồ
df = pd.DataFrame(results)
df.plot(x='C', y='TOI', kind='line')
```

### Kết quả:
```
C=50  → TOI=95.2   (hiệu quả/người: 1.90)
C=60  → TOI=118.5  (hiệu quả/người: 1.98)
C=70  → TOI=142.8  (hiệu quả/người: 2.04)
C=80  → TOI=165.3  (hiệu quả/người: 2.07) ← Optimal!
C=90  → TOI=180.1  (hiệu quả/người: 2.00)
C=100 → TOI=185.5  (hiệu quả/người: 1.89)
```

### Phân tích:
→ **Sweet spot tại C=80: Hiệu quả cao nhất per capita**
→ **Sau C=80, hiệu suất biên giảm**

---

## 🎓 Best Practices

### 1. Luôn chạy Mode 1 trước
```bash
# Biết được TOI tối đa có thể đạt
python optimizer.py "data.xlsx" 1
# Output: TOI_max = 185.5
```

### 2. Dùng Mode 2 với target thực tế
```bash
# Đặt target = 80-90% TOI_max
# Ví dụ: 185.5 * 0.85 = 157.7
python optimizer.py "data.xlsx" 2 157
```

### 3. Kiểm tra khả thi trước
```python
# Check: ∑aij <= C
min_required = sum(sum(aij for each dept) for each biz)
if min_required > C:
    print("Không khả thi! Cần điều chỉnh aij hoặc tăng C")
```

### 4. Lưu kết quả có timestamp
```bash
python optimizer.py "data.xlsx" 1
mv result.xlsx "result_$(date +%Y%m%d_%H%M%S).xlsx"
```

### 5. Version control cho data
```bash
git add "data_*.xlsx"
git commit -m "Data tháng 11/2025"
```

---

## 🎯 Tổng kết

| Use Case | Mode | Câu hỏi trả lời |
|----------|------|-----------------|
| 1 | Mode 1 | Phân bổ như thế nào để đạt TOI cao nhất? |
| 2 | Mode 2 | Cần bao nhiêu người cho mục tiêu X? |
| 3 | Mode 2 (nhiều lần) | So sánh hiệu quả giữa các mục tiêu |
| 4 | Mode 1 (nhiều lần) | Mở rộng nên tuyển ai trước? |
| 5 | Mode 1 | Thay đổi ràng buộc ảnh hưởng thế nào? |
| 6 | Mode 1 | What-if analysis với tham số khác |
| 7 | Mode 1 | Tối ưu nhiều đơn vị cùng lúc |
| 8 | Sensitivity | Quan hệ giữa nhân sự và TOI |

---

📖 **Xem thêm**: 
- [QUICKSTART.md](QUICKSTART.md) - Hướng dẫn nhanh
- [SETUP.md](SETUP.md) - Chi tiết kỹ thuật
- [README.md](README.md) - Mô hình toán học

