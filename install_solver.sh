#!/bin/bash
# Script cài đặt GLPK solver tự động

echo "============================================================"
echo "        CÀI ĐẶT GLPK SOLVER"
echo "============================================================"
echo ""

# Kiểm tra quyền sudo
if [ "$EUID" -ne 0 ]; then 
    echo "⚠️  Script này cần quyền sudo để cài đặt GLPK"
    echo ""
    echo "Vui lòng chạy với sudo:"
    echo "  sudo ./install_solver.sh"
    echo ""
    echo "Hoặc cài thủ công:"
    echo "  sudo apt-get update"
    echo "  sudo apt-get install -y glpk-utils"
    echo ""
    exit 1
fi

echo "📦 Cập nhật package list..."
apt-get update -qq

echo "📦 Cài đặt GLPK..."
apt-get install -y glpk-utils

echo ""
echo "✅ Kiểm tra cài đặt..."
if command -v glpsol &> /dev/null; then
    echo "✅ GLPK đã được cài đặt thành công!"
    echo ""
    glpsol --version
    echo ""
    echo "============================================================"
    echo "✅ HOÀN THÀNH!"
    echo ""
    echo "Bạn có thể chạy optimizer ngay:"
    echo "  python optimizer.py \"Bai toan phan bo toi uu dinh bien cho cac CN.xlsx\" 1"
    echo "============================================================"
else
    echo "❌ Lỗi: GLPK chưa được cài đặt đúng"
    exit 1
fi

