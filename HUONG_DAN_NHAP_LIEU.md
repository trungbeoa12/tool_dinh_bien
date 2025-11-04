# 📊 HƯỚNG DẪN NHẬP LIỆU FILE EXCEL

## 🎯 Cấu trúc File Excel Bắt Buộc

File Excel của bạn cần có các phần sau (theo thứ tự bất kỳ):

---

### 1. HEADER - Dòng đầu tiên

```
| Nghiệp vụ / Phòng ban | KHDN | KHCN | DVKH | PGD1 | PGD2 | PGD3 | ...
```

**Cột đầu tiên**: Tên nghiệp vụ  
**Các cột sau**: Tên phòng ban (tùy ý, có thể thêm hoặc bớt)

---

### 2. SECTION pij - Hệ số TOI

```
| pij (Hệ số TOI)        |      |      |      |      |      |      |
| TinDung                | 2.5  | 3.0  | 2.0  | 1.5  | 1.5  | 1.5  |
| GDV                    | 1.8  | 2.2  | 1.5  | 1.2  | 1.2  | 1.2  |
| BaoHiem                | 2.0  | 2.5  | 1.7  | 1.3  | 1.3  | 1.3  |
```

**Giải thích**:
- Dòng header: Phải có từ "pij" hoặc "Hệ số TOI" hoặc "he so"
- Các dòng sau: Tên nghiệp vụ + giá trị hệ số TOI cho mỗi phòng ban
- Giá trị: Số thực dương (ví dụ: 2.5, 3.0)

---

### 3. SECTION aij - Nhân sự tối thiểu

```
| aij (Nhân sự tối thiểu) |      |      |      |      |      |      |
| TinDung                 | 5    | 4    | 3    | 2    | 2    | 2    |
| GDV                     | 3    | 3    | 2    | 1    | 1    | 1    |
| BaoHiem                 | 4    | 3    | 2    | 2    | 2    | 2    |
```

**Giải thích**:
- Dòng header: Phải có từ "aij" hoặc "tối thiểu" hoặc "toi thieu"
- Các dòng sau: Số nhân sự tối thiểu cần thiết cho mỗi nghiệp vụ × phòng ban
- Giá trị: Số nguyên không âm (ví dụ: 5, 4, 3)

**⚠️ Quan trọng**: aij ≤ Qij (nhân sự tối thiểu phải ≤ giới hạn tối đa)

---

### 4. SECTION Qij - Giới hạn tối đa

```
| Qij (Giới hạn tối đa)  |      |      |      |      |      |      |
| TinDung                | 15   | 12   | 10   | 8    | 8    | 8    |
| GDV                    | 10   | 10   | 8    | 6    | 6    | 6    |
| BaoHiem                | 12   | 11   | 9    | 7    | 7    | 7    |
```

**Giải thích**:
- Dòng header: Phải có từ "Qij" hoặc "giới hạn" hoặc "tối đa" hoặc "gioi han"
- Các dòng sau: Số nhân sự tối đa có thể phân bổ
- Giá trị: Số nguyên dương (ví dụ: 15, 12, 10)

---

### 5. THAM SỐ C - Tổng nhân sự

```
| C (Tổng nhân sự)       | 100  |      |      |      |      |      |
```

**Giải thích**:
- Dòng có từ "C" và "tổng" hoặc "total"
- Giá trị ở cột thứ 2: Tổng số nhân sự toàn hệ thống
- Giá trị: Số nguyên dương (ví dụ: 100)

**⚠️ Quan trọng**: C ≥ Σ(aij) - tổng nhân sự phải đủ cho yêu cầu tối thiểu

---

### 6. THAM SỐ Target - Mục tiêu TOI (cho Mode 2)

```
| Target TOI             | 150  |      |      |      |      |      |
```

**Giải thích**:
- Dòng có từ "target" hoặc "mục tiêu" hoặc "muc tieu"
- Giá trị ở cột thứ 2: TOI mục tiêu cần đạt (cho Mode 2)
- Giá trị: Số thực dương (ví dụ: 150)

---

## 📝 VÍ DỤ FILE HOÀN CHỈNH

```
┌──────────────────────┬──────┬──────┬──────┬──────┬──────┬──────┐
│ Nghiệp vụ/Phòng ban  │ KHDN │ KHCN │ DVKH │ PGD1 │ PGD2 │ PGD3 │
├──────────────────────┼──────┼──────┼──────┼──────┼──────┼──────┤
│                      │      │      │      │      │      │      │
│ pij (Hệ số TOI)      │      │      │      │      │      │      │
│ TinDung              │ 2.5  │ 3.0  │ 2.0  │ 1.5  │ 1.5  │ 1.5  │
│ GDV                  │ 1.8  │ 2.2  │ 1.5  │ 1.2  │ 1.2  │ 1.2  │
│                      │      │      │      │      │      │      │
│ aij (NS tối thiểu)   │      │      │      │      │      │      │
│ TinDung              │ 5    │ 4    │ 3    │ 2    │ 2    │ 2    │
│ GDV                  │ 3    │ 3    │ 2    │ 1    │ 1    │ 1    │
│                      │      │      │      │      │      │      │
│ Qij (Giới hạn)       │      │      │      │      │      │      │
│ TinDung              │ 15   │ 12   │ 10   │ 8    │ 8    │ 8    │
│ GDV                  │ 10   │ 10   │ 8    │ 6    │ 6    │ 6    │
│                      │      │      │      │      │      │      │
│ C (Tổng nhân sự)     │ 100  │      │      │      │      │      │
│ Target TOI           │ 150  │      │      │      │      │      │
└──────────────────────┴──────┴──────┴──────┴──────┴──────┴──────┘
```

---

## ✅ CHECKLIST KHI TẠO FILE

- [ ] Sheet 1 chứa tất cả dữ liệu (hoặc sheet đầu tiên)
- [ ] Có header với tên các phòng ban
- [ ] Có section pij (Hệ số TOI)
- [ ] Có section aij (Nhân sự tối thiểu)
- [ ] Có section Qij (Giới hạn tối đa)
- [ ] Có giá trị C (Tổng nhân sự)
- [ ] Có giá trị Target (nếu dùng Mode 2)
- [ ] Tất cả giá trị là số (không phải text)
- [ ] Ràng buộc: aij ≤ Qij cho mọi ô
- [ ] Ràng buộc: Σ(aij) ≤ C

---

## 🎨 TIPS VÀ LƯU Ý

### 1. Keywords được nhận diện:
**Công cụ TỰ ĐỘNG phát hiện** các từ khóa sau (không phân biệt hoa thường):

- **pij**: "pij", "hệ số toi", "he so toi", "he so"
- **aij**: "aij", "tối thiểu", "toi thieu", "minimum"
- **Qij**: "qij", "giới hạn", "gioi han", "tối đa", "toi da", "maximum"
- **C**: "c" + ("tổng" hoặc "total")
- **Target**: "target", "mục tiêu", "muc tieu"

### 2. Linh hoạt về số nghiệp vụ:
```
✅ 2 nghiệp vụ: TinDung, GDV
✅ 3 nghiệp vụ: TinDung, GDV, BaoHiem
✅ 4+ nghiệp vụ: Tùy ý
```

### 3. Linh hoạt về số phòng ban:
```
✅ 6 phòng ban: KHDN, KHCN, DVKH, PGD1, PGD2, PGD3
✅ 3 phòng ban: KHDN, KHCN, DVKH
✅ 10+ phòng ban: Tùy ý
```

### 4. Thứ tự sections:
```
✅ Không cần đúng thứ tự
✅ Công cụ tự động tìm dựa vào keywords
```

### 5. Dòng trống:
```
✅ Có thể thêm dòng trống giữa các section
✅ Công cụ tự động bỏ qua
```

---

## 🚫 LỖI THƯỜNG GẶP

### ❌ Lỗi 1: Ô chứa text thay vì số
```
Sai:  | TinDung | "2.5"  | N/A   | None  |
Đúng: | TinDung | 2.5    | 0     | 0     |
```

### ❌ Lỗi 2: aij > Qij
```
Sai:  aij = 10, Qij = 8  (tối thiểu > giới hạn)
Đúng: aij = 5,  Qij = 10
```

### ❌ Lỗi 3: Σ(aij) > C
```
Sai:  Tổng aij = 120, C = 100  (cần nhiều hơn tổng)
Đúng: Tổng aij = 80,  C = 100
```

### ❌ Lỗi 4: Thiếu section
```
❌ Chỉ có pij, không có aij, Qij
✅ Phải có đủ: pij, aij, Qij, C
```

### ❌ Lỗi 5: Tên nghiệp vụ không khớp
```
Sai:  pij: "TinDung", aij: "Tin Dung" (khác nhau)
Đúng: pij: "TinDung", aij: "TinDung" (giống nhau)
```

---

## 🎯 CÁCH KIỂM TRA FILE CỦA BẠN

### Bước 1: Tạo file Excel theo cấu trúc trên

### Bước 2: Lưu file (ví dụ: `data_thang11.xlsx`)

### Bước 3: Thử chạy
```bash
python optimizer.py "data_thang11.xlsx" 1
```

### Bước 4: Nếu có lỗi, kiểm tra:
1. File có đúng format không?
2. Có đủ các section không?
3. Giá trị có phải số không?
4. Ràng buộc có hợp lý không?

---

## 🎬 TẠO FILE MẪU TỰ ĐỘNG

Nếu không chắc về cấu trúc, tạo file mẫu:

```bash
# Tạo file mẫu cơ bản
python create_sample_data.py

# Tạo file mẫu nâng cao (nhiều nghiệp vụ, phòng ban)
python create_sample_data.py advanced
```

Sau đó mở file `sample_data.xlsx` và chỉnh sửa theo dữ liệu của bạn!

---

## 📞 HỖ TRỢ

Nếu gặp khó khăn:
1. Xem file mẫu: `sample_data.xlsx`
2. Chạy kiểm tra: `python check_setup.py`
3. Đọc examples: `cat EXAMPLES.md`

---

**Chúc bạn nhập liệu thành công! 📊✨**

