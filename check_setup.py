#!/usr/bin/env python3
"""
Script kiểm tra môi trường và dependencies
"""

import sys
import subprocess

def check_python_version():
    """Kiểm tra phiên bản Python"""
    print("🐍 Kiểm tra Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (cần >= 3.8)")
        return False

def check_package(package_name, import_name=None):
    """Kiểm tra package Python"""
    if import_name is None:
        import_name = package_name
    
    try:
        module = __import__(import_name)
        version = getattr(module, '__version__', 'unknown')
        print(f"   ✅ {package_name} ({version})")
        return True
    except ImportError:
        print(f"   ❌ {package_name} - chưa cài đặt")
        print(f"      → pip install {package_name}")
        return False

def check_solver(solver_name):
    """Kiểm tra solver"""
    try:
        import pyomo.environ as pyo
        from pyomo.opt import SolverFactory
        solver = SolverFactory(solver_name)
        if solver.available():
            print(f"   ✅ {solver_name.upper()}")
            return True
        else:
            print(f"   ❌ {solver_name.upper()} - không khả dụng")
            return False
    except Exception as e:
        print(f"   ❌ {solver_name.upper()} - không khả dụng")
        return False

def check_command(command):
    """Kiểm tra command line tool"""
    try:
        result = subprocess.run(
            [command, '--version'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=5
        )
        if result.returncode == 0:
            return True
        return False
    except:
        return False

def main():
    print("\n" + "="*60)
    print(" "*15 + "KIỂM TRA MÔI TRƯỜNG")
    print("="*60 + "\n")
    
    all_ok = True
    
    # 1. Python version
    all_ok &= check_python_version()
    print()
    
    # 2. Python packages
    print("📦 Kiểm tra Python packages...")
    all_ok &= check_package('pandas')
    all_ok &= check_package('openpyxl')
    all_ok &= check_package('pyomo')
    print()
    
    # 3. Solvers
    print("🔧 Kiểm tra Solvers...")
    solvers_found = False
    
    # Kiểm tra GLPK
    if check_command('glpsol'):
        print("   ✅ GLPK (glpsol)")
        solvers_found = True
    else:
        print("   ❌ GLPK (glpsol) - chưa cài đặt")
        print("      → sudo apt-get install glpk-utils")
    
    # Kiểm tra CBC
    if check_command('cbc'):
        print("   ✅ CBC")
        solvers_found = True
    else:
        print("   ❌ CBC - chưa cài đặt")
        print("      → sudo apt-get install coinor-cbc")
    
    # Kiểm tra Pyomo có thấy solver không
    print("\n🔍 Kiểm tra Solvers qua Pyomo...")
    try:
        pyomo_solvers = []
        for s in ['glpk', 'cbc', 'cplex', 'gurobi', 'ipopt']:
            if check_solver(s):
                pyomo_solvers.append(s)
                solvers_found = True
        
        if not pyomo_solvers:
            print("\n   ⚠️  CẢNH BÁO: Không tìm thấy solver nào!")
            print("   Cần ít nhất một solver để chạy optimizer.")
            all_ok = False
    except ImportError:
        print("   ❌ Không thể import pyomo")
        all_ok = False
    
    print()
    
    # 4. File Excel mẫu
    print("📄 Kiểm tra file Excel mẫu...")
    import os
    excel_file = "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx"
    if os.path.exists(excel_file):
        print(f"   ✅ {excel_file}")
    else:
        print(f"   ⚠️  Không tìm thấy file mẫu")
    
    print()
    print("="*60)
    
    if all_ok and solvers_found:
        print("✅ TẤT CẢ ĐÃ SẴN SÀNG!")
        print("\nBạn có thể chạy optimizer:")
        print('  python optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1')
    else:
        print("⚠️  MỘT SỐ THÀNH PHẦN CHƯA SẴN SÀNG")
        print("\nVui lòng cài đặt các package/solver còn thiếu.")
        print("Xem hướng dẫn chi tiết trong SETUP.md")
    
    print("="*60 + "\n")
    
    return 0 if (all_ok and solvers_found) else 1

if __name__ == "__main__":
    exit(main())

