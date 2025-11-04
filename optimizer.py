#!/usr/bin/env python3
"""
Công cụ tối ưu hóa phân bổ nhân sự sử dụng Pyomo
Hỗ trợ 2 chế độ:
  - Mode 1: Maximize TOI
  - Mode 2: Minimize nhân sự với TOI >= target
"""

import pandas as pd
import pyomo.environ as pyo
from pyomo.opt import SolverFactory
import sys
import os


def load_excel(file_path):
    """
    Đọc dữ liệu từ file Excel
    
    Returns:
        dict: {
            'P_data': DataFrame với hệ số TOI (pij),
            'A_data': DataFrame với nhân sự tối thiểu (aij),
            'Q_data': DataFrame với giới hạn tối đa (Qij),
            'C_total': Tổng nhân sự toàn hệ thống,
            'target': Ngưỡng TOI mục tiêu (cho mode 2),
            'businesses': list nghiệp vụ,
            'departments': list phòng ban
        }
    """
    print(f"\n{'='*60}")
    print(f"ĐỌC DỮ LIỆU TỪ FILE: {os.path.basename(file_path)}")
    print(f"{'='*60}")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Không tìm thấy file: {file_path}")
    
    # Đọc tất cả các sheet
    excel_file = pd.ExcelFile(file_path)
    print(f"\nCác sheet trong file: {excel_file.sheet_names}")
    
    # Đọc sheet đầu tiên (hoặc sheet có tên cụ thể)
    main_sheet = excel_file.sheet_names[0]
    df = pd.read_excel(file_path, sheet_name=main_sheet)
    
    print(f"\nĐọc sheet: '{main_sheet}'")
    print(f"Kích thước dữ liệu: {df.shape}")
    print(f"\nCác cột: {df.columns.tolist()}")
    
    # Tự động phát hiện cấu trúc
    data = {}
    
    # Tìm cột nghiệp vụ (thường là cột đầu tiên)
    business_col = df.columns[0]
    businesses = df[business_col].dropna().unique().tolist()
    
    # Tìm các cột phòng ban (loại bỏ cột nghiệp vụ và các cột metadata)
    dept_cols = [col for col in df.columns[1:] if not pd.isna(col) and col.strip() != '']
    
    # Tìm các bảng dữ liệu dựa trên từ khóa
    sections = {}
    for idx, row in df.iterrows():
        first_val = str(row[business_col]).strip().lower() if not pd.isna(row[business_col]) else ''
        
        # Phát hiện các section: pij, aij, Qij, C, target
        if 'pij' in first_val or 'hệ số toi' in first_val or 'he so' in first_val:
            sections['P'] = idx
        elif 'aij' in first_val or 'tối thiểu' in first_val or 'toi thieu' in first_val:
            sections['A'] = idx
        elif 'qij' in first_val or 'giới hạn' in first_val or 'gioi han' in first_val or 'tối đa' in first_val:
            sections['Q'] = idx
        elif first_val.startswith('c') and ('tổng' in first_val or 'total' in first_val):
            # Tìm giá trị C
            for col in dept_cols:
                val = row[col]
                if not pd.isna(val) and isinstance(val, (int, float)):
                    data['C_total'] = int(val)
                    break
        elif 'target' in first_val or 'mục tiêu' in first_val or 'muc tieu' in first_val:
            # Tìm giá trị target
            for col in dept_cols:
                val = row[col]
                if not pd.isna(val) and isinstance(val, (int, float)):
                    data['target'] = float(val)
                    break
    
    print(f"\nCác section phát hiện: {sections}")
    
    # Đọc dữ liệu cho từng section
    def read_section(start_idx, num_rows=2):
        """Đọc section data với số dòng nghiệp vụ"""
        section_df = df.iloc[start_idx:start_idx+num_rows+1].copy()
        
        # Lấy tên nghiệp vụ
        biz_names = []
        for i in range(1, num_rows+1):
            if start_idx+i < len(df):
                biz = df.iloc[start_idx+i][business_col]
                if not pd.isna(biz):
                    biz_names.append(str(biz).strip())
        
        # Tạo DataFrame với index là nghiệp vụ, columns là phòng ban
        result = pd.DataFrame(index=biz_names, columns=dept_cols)
        
        for i, biz in enumerate(biz_names):
            for col in dept_cols:
                val = df.iloc[start_idx+i+1][col]
                if not pd.isna(val):
                    result.at[biz, col] = float(val)
                else:
                    result.at[biz, col] = 0.0
        
        return result
    
    # Đọc từng section (giả sử mỗi section có 2 nghiệp vụ: TinDung, GDV)
    num_businesses = 2  # Có thể điều chỉnh
    
    if 'P' in sections:
        data['P_data'] = read_section(sections['P'], num_businesses)
        print(f"\nHệ số TOI (pij):\n{data['P_data']}")
    
    if 'A' in sections:
        data['A_data'] = read_section(sections['A'], num_businesses)
        print(f"\nNhân sự tối thiểu (aij):\n{data['A_data']}")
    
    if 'Q' in sections:
        data['Q_data'] = read_section(sections['Q'], num_businesses)
        print(f"\nGiới hạn tối đa (Qij):\n{data['Q_data']}")
    
    # Lấy danh sách nghiệp vụ và phòng ban
    data['businesses'] = data['P_data'].index.tolist() if 'P_data' in data else []
    data['departments'] = dept_cols
    
    print(f"\nNghiệp vụ: {data['businesses']}")
    print(f"Phòng ban: {data['departments']}")
    print(f"Tổng nhân sự (C): {data.get('C_total', 'Chưa xác định')}")
    print(f"Target TOI: {data.get('target', 'Chưa xác định')}")
    
    return data


def build_model(data, mode=1, y_target=None):
    """
    Xây dựng mô hình tối ưu hóa Pyomo
    
    Args:
        data: dict từ load_excel()
        mode: 1 (Maximize TOI) hoặc 2 (Minimize nhân sự với TOI >= target)
        y_target: Ngưỡng TOI mục tiêu cho mode 2
    
    Returns:
        model: Pyomo ConcreteModel
    """
    print(f"\n{'='*60}")
    print(f"XÂY DỰNG MÔ HÌNH - MODE {mode}")
    print(f"{'='*60}")
    
    model = pyo.ConcreteModel()
    
    # Tập hợp
    model.I = pyo.Set(initialize=data['businesses'])  # Nghiệp vụ
    model.J = pyo.Set(initialize=data['departments'])  # Phòng ban
    
    print(f"\nTập nghiệp vụ (I): {list(model.I)}")
    print(f"Tập phòng ban (J): {list(model.J)}")
    
    # Tham số
    P_dict = {(i, j): data['P_data'].at[i, j] 
              for i in model.I for j in model.J}
    A_dict = {(i, j): data['A_data'].at[i, j] 
              for i in model.I for j in model.J}
    Q_dict = {(i, j): data['Q_data'].at[i, j] 
              for i in model.I for j in model.J}
    
    model.p = pyo.Param(model.I, model.J, initialize=P_dict, mutable=False)
    model.a = pyo.Param(model.I, model.J, initialize=A_dict, mutable=False)
    model.Q = pyo.Param(model.I, model.J, initialize=Q_dict, mutable=False)
    model.C = pyo.Param(initialize=data.get('C_total', 100), mutable=False)
    
    # Biến quyết định: số nhân sự phân bổ
    model.x = pyo.Var(model.I, model.J, domain=pyo.NonNegativeIntegers)
    
    # Ràng buộc: Nhân sự tối thiểu
    def min_staff_rule(model, i, j):
        return model.x[i, j] >= model.a[i, j]
    model.min_staff = pyo.Constraint(model.I, model.J, rule=min_staff_rule)
    
    # Ràng buộc: Giới hạn tối đa
    def max_limit_rule(model, i, j):
        return model.x[i, j] <= model.Q[i, j]
    model.max_limit = pyo.Constraint(model.I, model.J, rule=max_limit_rule)
    
    # Ràng buộc: Tổng nhân sự
    def total_staff_rule(model):
        return sum(model.x[i, j] for i in model.I for j in model.J) <= model.C
    model.total_staff = pyo.Constraint(rule=total_staff_rule)
    
    # Hàm mục tiêu
    if mode == 1:
        # Mode 1: Maximize TOI
        def objective_rule(model):
            return sum(model.p[i, j] * model.x[i, j] for i in model.I for j in model.J)
        model.objective = pyo.Objective(rule=objective_rule, sense=pyo.maximize)
        print("\nHàm mục tiêu: MAXIMIZE ∑(pij * xij)")
        
    elif mode == 2:
        # Mode 2: Minimize nhân sự với TOI >= target
        if y_target is None:
            y_target = data.get('target', 0)
        
        model.y_target = pyo.Param(initialize=y_target, mutable=False)
        
        # Ràng buộc: TOI >= target
        def toi_target_rule(model):
            return sum(model.p[i, j] * model.x[i, j] for i in model.I for j in model.J) >= model.y_target
        model.toi_target = pyo.Constraint(rule=toi_target_rule)
        
        # Hàm mục tiêu: Minimize tổng nhân sự
        def objective_rule(model):
            return sum(model.x[i, j] for i in model.I for j in model.J)
        model.objective = pyo.Objective(rule=objective_rule, sense=pyo.minimize)
        print(f"\nHàm mục tiêu: MINIMIZE ∑xij")
        print(f"Ràng buộc: TOI >= {y_target}")
    
    print("\nCác ràng buộc:")
    print("  - Nhân sự tối thiểu: xij >= aij")
    print("  - Giới hạn tối đa: xij <= Qij")
    print(f"  - Tổng nhân sự: ∑xij <= {model.C.value}")
    
    return model


def solve_model(model):
    """
    Giải mô hình tối ưu hóa
    
    Args:
        model: Pyomo ConcreteModel
    
    Returns:
        results: Kết quả từ solver
    """
    print(f"\n{'='*60}")
    print("GIẢI MÔ HÌNH")
    print(f"{'='*60}")
    
    # Tự động tìm solver khả dụng
    # Thứ tự ưu tiên: glpk, cbc, cplex, gurobi, ipopt
    available_solvers = ['glpk', 'cbc', 'cplex', 'gurobi', 'ipopt']
    solver_name = None
    
    for s in available_solvers:
        try:
            solver = SolverFactory(s)
            if solver.available():
                solver_name = s
                break
        except:
            continue
    
    if solver_name is None:
        print("\n✗ Không tìm thấy solver nào khả dụng!")
        print("Vui lòng cài đặt ít nhất một trong các solver sau:")
        print("  - GLPK: sudo apt-get install glpk-utils")
        print("  - CBC: sudo apt-get install coinor-cbc")
        raise RuntimeError("No solver available")
    
    solver = SolverFactory(solver_name)
    print(f"\nSolver: {solver_name.upper()}")
    print("Đang giải...")
    
    results = solver.solve(model, tee=False)
    
    # Kiểm tra kết quả
    if results.solver.status == pyo.SolverStatus.ok:
        if results.solver.termination_condition == pyo.TerminationCondition.optimal:
            print("✓ Tìm thấy nghiệm tối ưu!")
        elif results.solver.termination_condition == pyo.TerminationCondition.feasible:
            print("✓ Tìm thấy nghiệm khả thi (có thể không tối ưu)")
        else:
            print(f"! Trạng thái: {results.solver.termination_condition}")
    else:
        print(f"✗ Solver không thành công: {results.solver.status}")
    
    return results


def display_results(model):
    """
    Hiển thị kết quả ra terminal
    
    Args:
        model: Pyomo ConcreteModel đã giải
    """
    print(f"\n{'='*60}")
    print("KẾT QUẢ TỐI ƯU")
    print(f"{'='*60}")
    
    # Tính tổng TOI và tổng nhân sự
    total_toi = sum(pyo.value(model.p[i, j] * model.x[i, j]) 
                    for i in model.I for j in model.J)
    total_staff = sum(pyo.value(model.x[i, j]) 
                      for i in model.I for j in model.J)
    
    print(f"\n{'Giá trị mục tiêu:':<30} {pyo.value(model.objective):>15.2f}")
    print(f"{'Tổng TOI (∑pij*xij):':<30} {total_toi:>15.2f}")
    print(f"{'Tổng nhân sự (∑xij):':<30} {int(total_staff):>15}")
    print(f"{'Giới hạn nhân sự (C):':<30} {int(pyo.value(model.C)):>15}")
    print(f"{'Tỷ lệ sử dụng:':<30} {total_staff/pyo.value(model.C)*100:>14.1f}%")
    
    # Bảng phân bổ nhân sự
    print(f"\n{'BẢNG PHÂN BỔ NHÂN SỰ (xij)':^60}")
    print(f"{'-'*60}")
    
    # Header
    depts = list(model.J)
    header = f"{'Nghiệp vụ':<15}"
    for dept in depts:
        header += f"{dept:>10}"
    header += f"{'Tổng':>10}"
    print(header)
    print(f"{'-'*60}")
    
    # Từng nghiệp vụ
    for biz in model.I:
        row = f"{biz:<15}"
        row_total = 0
        for dept in depts:
            val = int(pyo.value(model.x[biz, dept]))
            row += f"{val:>10}"
            row_total += val
        row += f"{row_total:>10}"
        print(row)
    
    # Tổng theo phòng ban
    footer = f"{'Tổng':<15}"
    for dept in depts:
        col_total = sum(int(pyo.value(model.x[biz, dept])) for biz in model.I)
        footer += f"{col_total:>10}"
    footer += f"{int(total_staff):>10}"
    print(f"{'-'*60}")
    print(footer)
    
    # Bảng TOI theo phòng ban
    print(f"\n{'TOI THEO PHÒNG BAN (pij*xij)':^60}")
    print(f"{'-'*60}")
    
    header = f"{'Nghiệp vụ':<15}"
    for dept in depts:
        header += f"{dept:>10}"
    header += f"{'Tổng':>10}"
    print(header)
    print(f"{'-'*60}")
    
    for biz in model.I:
        row = f"{biz:<15}"
        row_total = 0
        for dept in depts:
            val = pyo.value(model.p[biz, dept] * model.x[biz, dept])
            row += f"{val:>10.1f}"
            row_total += val
        row += f"{row_total:>10.1f}"
        print(row)
    
    footer = f"{'Tổng':<15}"
    for dept in depts:
        col_total = sum(pyo.value(model.p[biz, dept] * model.x[biz, dept]) for biz in model.I)
        footer += f"{col_total:>10.1f}"
    footer += f"{total_toi:>10.1f}"
    print(f"{'-'*60}")
    print(footer)


def export_result(model, output_path, input_data):
    """
    Xuất kết quả ra file Excel
    
    Args:
        model: Pyomo ConcreteModel đã giải
        output_path: Đường dẫn file output
        input_data: Dữ liệu đầu vào từ load_excel()
    """
    print(f"\n{'='*60}")
    print("XUẤT KẾT QUẢ")
    print(f"{'='*60}")
    
    # Tạo DataFrame cho kết quả
    depts = list(model.J)
    
    # Bảng phân bổ nhân sự
    x_data = []
    for biz in model.I:
        row = {'Nghiệp vụ': biz}
        for dept in depts:
            row[dept] = int(pyo.value(model.x[biz, dept]))
        x_data.append(row)
    
    df_x = pd.DataFrame(x_data)
    df_x['Tổng'] = df_x[depts].sum(axis=1)
    
    # Thêm dòng tổng
    total_row = {'Nghiệp vụ': 'Tổng'}
    for dept in depts:
        total_row[dept] = df_x[dept].sum()
    total_row['Tổng'] = df_x['Tổng'].sum()
    df_x = pd.concat([df_x, pd.DataFrame([total_row])], ignore_index=True)
    
    # Bảng TOI
    toi_data = []
    for biz in model.I:
        row = {'Nghiệp vụ': biz}
        for dept in depts:
            row[dept] = pyo.value(model.p[biz, dept] * model.x[biz, dept])
        toi_data.append(row)
    
    df_toi = pd.DataFrame(toi_data)
    df_toi['Tổng'] = df_toi[depts].sum(axis=1)
    
    # Thêm dòng tổng
    total_row = {'Nghiệp vụ': 'Tổng'}
    for dept in depts:
        total_row[dept] = df_toi[dept].sum()
    total_row['Tổng'] = df_toi['Tổng'].sum()
    df_toi = pd.concat([df_toi, pd.DataFrame([total_row])], ignore_index=True)
    
    # Tổng hợp thông tin
    summary = pd.DataFrame({
        'Chỉ số': ['Tổng TOI', 'Tổng nhân sự', 'Giới hạn nhân sự', 'Tỷ lệ sử dụng (%)'],
        'Giá trị': [
            df_toi['Tổng'].iloc[-1],
            int(df_x['Tổng'].iloc[-1]),
            int(pyo.value(model.C)),
            df_x['Tổng'].iloc[-1] / pyo.value(model.C) * 100
        ]
    })
    
    # Xuất ra Excel
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        summary.to_excel(writer, sheet_name='Tổng hợp', index=False)
        df_x.to_excel(writer, sheet_name='Phân bổ nhân sự', index=False)
        df_toi.to_excel(writer, sheet_name='TOI chi tiết', index=False)
        
        # Thêm dữ liệu đầu vào
        if 'P_data' in input_data:
            input_data['P_data'].to_excel(writer, sheet_name='Input - Hệ số TOI')
        if 'A_data' in input_data:
            input_data['A_data'].to_excel(writer, sheet_name='Input - NS tối thiểu')
        if 'Q_data' in input_data:
            input_data['Q_data'].to_excel(writer, sheet_name='Input - Giới hạn')
    
    print(f"\n✓ Đã xuất kết quả ra file: {output_path}")


def main():
    """
    Hàm chính để chạy công cụ
    """
    print("\n" + "="*60)
    print(" "*10 + "CÔNG CỤ TỐI ƯU HÓA PHÂN BỔ NHÂN SỰ")
    print("="*60)
    
    # Nhập đường dẫn file
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = input("\nNhập đường dẫn file Excel: ").strip()
    
    # Kiểm tra file tồn tại
    if not os.path.exists(input_file):
        print(f"\n✗ Lỗi: Không tìm thấy file '{input_file}'")
        return
    
    # Chọn mode
    print("\nChọn chế độ tối ưu:")
    print("  1. Maximize TOI (với ràng buộc nhân sự)")
    print("  2. Minimize nhân sự (với TOI >= target)")
    
    if len(sys.argv) > 2:
        mode = int(sys.argv[2])
    else:
        mode = int(input("\nNhập mode (1 hoặc 2): ").strip())
    
    # Nhập target nếu mode 2
    y_target = None
    if mode == 2:
        if len(sys.argv) > 3:
            y_target = float(sys.argv[3])
        else:
            y_target_input = input("\nNhập TOI target (Enter để dùng giá trị từ Excel): ").strip()
            if y_target_input:
                y_target = float(y_target_input)
    
    try:
        # Bước 1: Đọc dữ liệu
        data = load_excel(input_file)
        
        # Bước 2: Xây dựng mô hình
        model = build_model(data, mode=mode, y_target=y_target)
        
        # Bước 3: Giải mô hình
        results = solve_model(model)
        
        # Bước 4: Hiển thị kết quả
        display_results(model)
        
        # Bước 5: Xuất kết quả
        output_dir = os.path.dirname(input_file)
        output_file = os.path.join(output_dir, "result.xlsx")
        export_result(model, output_file, data)
        
        print(f"\n{'='*60}")
        print("✓ HOÀN THÀNH!")
        print(f"{'='*60}\n")
        
    except Exception as e:
        print(f"\n✗ Lỗi: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())


