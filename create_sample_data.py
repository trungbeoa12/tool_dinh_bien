#!/usr/bin/env python3
"""
Script tạo file Excel mẫu để test optimizer
"""

import pandas as pd
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
import os

def create_sample_excel(filename="sample_data.xlsx"):
    """Tạo file Excel mẫu với dữ liệu demo"""
    
    print(f"\n{'='*60}")
    print("TẠO FILE EXCEL MẪU")
    print(f"{'='*60}\n")
    
    # Định nghĩa dữ liệu
    departments = ['KHDN', 'KHCN', 'DVKH', 'PGD1', 'PGD2', 'PGD3']
    businesses = ['TinDung', 'GDV']
    
    # Hệ số TOI (pij) - nghiệp vụ TinDung có hệ số cao hơn
    p_data = {
        'TinDung': [2.5, 3.0, 2.0, 1.5, 1.5, 1.5],
        'GDV':     [1.8, 2.2, 1.5, 1.2, 1.2, 1.2]
    }
    
    # Nhân sự tối thiểu (aij)
    a_data = {
        'TinDung': [5, 4, 3, 2, 2, 2],
        'GDV':     [3, 3, 2, 1, 1, 1]
    }
    
    # Giới hạn tối đa (Qij)
    q_data = {
        'TinDung': [15, 12, 10, 8, 8, 8],
        'GDV':     [10, 10, 8, 6, 6, 6]
    }
    
    # Tổng nhân sự và target
    C_total = 100
    target_toi = 150
    
    # Tạo DataFrame
    data = []
    
    # Header
    data.append(['Nghiệp vụ / Phòng ban'] + departments)
    
    # Phần pij
    data.append([''])
    data.append(['pij (Hệ số TOI)'] + [''] * len(departments))
    for biz in businesses:
        data.append([biz] + p_data[biz])
    
    # Phần aij
    data.append([''])
    data.append(['aij (Nhân sự tối thiểu)'] + [''] * len(departments))
    for biz in businesses:
        data.append([biz] + a_data[biz])
    
    # Phần Qij
    data.append([''])
    data.append(['Qij (Giới hạn tối đa)'] + [''] * len(departments))
    for biz in businesses:
        data.append([biz] + q_data[biz])
    
    # Tổng nhân sự và target
    data.append([''])
    data.append(['C (Tổng nhân sự)', C_total] + [''] * (len(departments) - 1))
    data.append(['Target TOI', target_toi] + [''] * (len(departments) - 1))
    
    # Tạo DataFrame
    df = pd.DataFrame(data)
    
    # Lưu ra Excel
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Data', index=False, header=False)
        
        # Format đẹp
        workbook = writer.book
        worksheet = writer.sheets['Data']
        
        # Style cho header sections
        header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=11)
        
        # Style cho các dòng section
        section_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
        section_font = Font(bold=True, size=10)
        
        # Format header chính (dòng 1)
        for col in range(1, len(departments) + 2):
            cell = worksheet.cell(row=1, column=col)
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        # Format các section headers
        for row in [3, 7, 11]:  # pij, aij, Qij
            cell = worksheet.cell(row=row, column=1)
            cell.fill = section_fill
            cell.font = section_font
        
        # Format C và Target
        for row in [15, 16]:
            cell = worksheet.cell(row=row, column=1)
            cell.font = Font(bold=True, size=10)
            cell.fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
            cell = worksheet.cell(row=row, column=2)
            cell.font = Font(bold=True, size=10)
        
        # Đặt width cột
        worksheet.column_dimensions['A'].width = 25
        for col in ['B', 'C', 'D', 'E', 'F', 'G']:
            worksheet.column_dimensions[col].width = 12
        
        # Center align cho số
        for row in range(2, 17):
            for col in range(2, len(departments) + 2):
                cell = worksheet.cell(row=row, column=col)
                cell.alignment = Alignment(horizontal='center', vertical='center')
    
    print(f"✅ Đã tạo file: {filename}")
    print(f"   - {len(businesses)} nghiệp vụ: {', '.join(businesses)}")
    print(f"   - {len(departments)} phòng ban: {', '.join(departments)}")
    print(f"   - Tổng nhân sự (C): {C_total}")
    print(f"   - Target TOI: {target_toi}")
    
    # Tính toán một số chỉ số
    min_staff = sum(sum(a_data[biz]) for biz in businesses)
    max_staff = sum(sum(q_data[biz]) for biz in businesses)
    
    print(f"\n📊 Thống kê:")
    print(f"   - Nhân sự tối thiểu: {min_staff}")
    print(f"   - Nhân sự tối đa có thể: {max_staff}")
    print(f"   - Giới hạn hệ thống: {C_total}")
    
    if min_staff > C_total:
        print(f"\n⚠️  CẢNH BÁO: Nhân sự tối thiểu ({min_staff}) > Giới hạn ({C_total})")
        print("   Bài toán không khả thi với dữ liệu này!")
    else:
        print(f"\n✅ Dữ liệu hợp lệ - có thể tối ưu hóa!")
    
    print(f"\n{'='*60}")
    print("CÁCH SỬ DỤNG:")
    print(f"{'='*60}")
    print(f'\n  python optimizer.py "{filename}" 1')
    print(f'  python optimizer.py "{filename}" 2 {target_toi}')
    print()
    
    return filename

def create_advanced_sample(filename="sample_data_advanced.xlsx"):
    """Tạo file Excel mẫu phức tạp hơn với nhiều nghiệp vụ và phòng ban"""
    
    print(f"\n{'='*60}")
    print("TẠO FILE EXCEL MẪU (NÂNG CAO)")
    print(f"{'='*60}\n")
    
    # Nhiều phòng ban và nghiệp vụ hơn
    departments = ['KHDN', 'KHCN', 'DVKH', 'PGD1', 'PGD2', 'PGD3', 'PGD4', 'PGD5']
    businesses = ['TinDung', 'GDV', 'BaoHiem', 'TheTD']
    
    # Dữ liệu random nhưng hợp lý
    import random
    random.seed(42)
    
    p_data = {}
    a_data = {}
    q_data = {}
    
    for biz in businesses:
        p_data[biz] = [round(random.uniform(1.0, 3.5), 1) for _ in departments]
        a_data[biz] = [random.randint(1, 4) for _ in departments]
        q_data[biz] = [a + random.randint(5, 8) for a in a_data[biz]]
    
    C_total = 150
    target_toi = 250
    
    # Tạo DataFrame
    data = []
    data.append(['Nghiệp vụ / Phòng ban'] + departments)
    
    # Phần pij
    data.append([''])
    data.append(['pij (Hệ số TOI)'] + [''] * len(departments))
    for biz in businesses:
        data.append([biz] + p_data[biz])
    
    # Phần aij
    data.append([''])
    data.append(['aij (Nhân sự tối thiểu)'] + [''] * len(departments))
    for biz in businesses:
        data.append([biz] + a_data[biz])
    
    # Phần Qij
    data.append([''])
    data.append(['Qij (Giới hạn tối đa)'] + [''] * len(departments))
    for biz in businesses:
        data.append([biz] + q_data[biz])
    
    # Tổng nhân sự và target
    data.append([''])
    data.append(['C (Tổng nhân sự)', C_total] + [''] * (len(departments) - 1))
    data.append(['Target TOI', target_toi] + [''] * (len(departments) - 1))
    
    # Tạo DataFrame và lưu
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False, header=False)
    
    print(f"✅ Đã tạo file: {filename}")
    print(f"   - {len(businesses)} nghiệp vụ: {', '.join(businesses)}")
    print(f"   - {len(departments)} phòng ban")
    print(f"   - Tổng nhân sự (C): {C_total}")
    print(f"   - Target TOI: {target_toi}")
    
    return filename

def main():
    print("\n" + "="*60)
    print(" "*15 + "TẠO DỮ LIỆU MẪU")
    print("="*60)
    
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == 'advanced':
        # Tạo file nâng cao
        filename = create_advanced_sample()
    else:
        # Tạo file cơ bản
        filename = create_sample_excel()
    
    print("\n✅ HOÀN THÀNH!\n")
    return 0

if __name__ == "__main__":
    exit(main())

