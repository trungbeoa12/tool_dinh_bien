#!/bin/bash
# All-in-one script: Setup và chạy optimizer

set -e  # Exit on error

echo ""
echo "============================================================"
echo "      CÔNG CỤ TỐI ƯU HÓA PHÂN BỔ NHÂN SỰ"
echo "           Setup & Run Script"
echo "============================================================"
echo ""

# Màu sắc
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function để in có màu
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Bước 1: Kiểm tra Python
echo "📍 Bước 1/5: Kiểm tra Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    print_success "Python $PYTHON_VERSION"
else
    print_error "Python 3 không được cài đặt!"
    exit 1
fi
echo ""

# Bước 2: Cài packages Python
echo "📍 Bước 2/5: Cài đặt Python packages..."
if pip list | grep -E "(pandas|openpyxl|pyomo)" > /dev/null 2>&1; then
    print_warning "Các package đã được cài đặt, kiểm tra..."
fi

pip install -q pandas openpyxl pyomo
print_success "Packages: pandas, openpyxl, pyomo"
echo ""

# Bước 3: Kiểm tra solver
echo "📍 Bước 3/5: Kiểm tra solver..."
SOLVER_FOUND=false

if command -v glpsol &> /dev/null; then
    print_success "GLPK solver đã có"
    SOLVER_FOUND=true
elif command -v cbc &> /dev/null; then
    print_success "CBC solver đã có"
    SOLVER_FOUND=true
else
    print_warning "Không tìm thấy solver!"
    echo ""
    echo "Bạn cần cài đặt ít nhất một solver:"
    echo "  Option 1: sudo apt-get install glpk-utils"
    echo "  Option 2: sudo apt-get install coinor-cbc"
    echo ""
    read -p "Bạn có muốn cài GLPK ngay bây giờ? (y/N) " -n 1 -r
    echo ""
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Đang cài đặt GLPK (cần quyền sudo)..."
        sudo apt-get update -qq
        sudo apt-get install -y glpk-utils
        
        if command -v glpsol &> /dev/null; then
            print_success "GLPK đã được cài đặt"
            SOLVER_FOUND=true
        else
            print_error "Không thể cài GLPK"
        fi
    else
        print_warning "Bỏ qua cài solver - optimizer sẽ không chạy được"
    fi
fi
echo ""

# Bước 4: Chạy kiểm tra đầy đủ
echo "📍 Bước 4/5: Kiểm tra toàn bộ hệ thống..."
if python3 check_setup.py > /dev/null 2>&1; then
    print_success "Hệ thống sẵn sàng!"
else
    print_warning "Một số thành phần chưa sẵn sàng"
    echo ""
    echo "Chạy chi tiết:"
    echo "  python check_setup.py"
fi
echo ""

# Bước 5: Tạo data mẫu nếu chưa có
echo "📍 Bước 5/5: Kiểm tra file dữ liệu..."
DATA_FILE="Bai toan phan bo toi uu dinh bien cho cac CN.xlsx"

if [ -f "$DATA_FILE" ]; then
    print_success "File dữ liệu: $DATA_FILE"
    USE_FILE="$DATA_FILE"
elif [ -f "sample_data.xlsx" ]; then
    print_success "File mẫu: sample_data.xlsx"
    USE_FILE="sample_data.xlsx"
else
    print_warning "Không tìm thấy file dữ liệu"
    echo "Đang tạo file mẫu..."
    python3 create_sample_data.py > /dev/null 2>&1
    
    if [ -f "sample_data.xlsx" ]; then
        print_success "Đã tạo sample_data.xlsx"
        USE_FILE="sample_data.xlsx"
    else
        print_error "Không thể tạo file mẫu"
        exit 1
    fi
fi
echo ""

# Tổng kết
echo "============================================================"
echo "           ✅ SETUP HOÀN TẤT!"
echo "============================================================"
echo ""

if [ "$SOLVER_FOUND" = true ]; then
    echo "🎯 Bạn có thể chạy optimizer ngay:"
    echo ""
    echo "  📈 Mode 1 - Maximize TOI:"
    echo "     python optimizer.py \"$USE_FILE\" 1"
    echo ""
    echo "  📊 Mode 2 - Minimize nhân sự (TOI >= 150):"
    echo "     python optimizer.py \"$USE_FILE\" 2 150"
    echo ""
    echo "  🎬 Hoặc chạy script demo:"
    echo "     ./run_example.sh"
    echo ""
    
    # Tùy chọn chạy ngay
    read -p "Bạn có muốn chạy Mode 1 ngay không? (y/N) " -n 1 -r
    echo ""
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo ""
        echo "🚀 Đang chạy optimizer Mode 1..."
        echo ""
        python3 optimizer.py "$USE_FILE" 1
    fi
else
    print_error "Không có solver - vui lòng cài GLPK hoặc CBC"
    echo ""
    echo "Cài đặt:"
    echo "  sudo apt-get install glpk-utils"
fi

echo ""
echo "============================================================"
echo "📚 Tài liệu:"
echo "   - QUICKSTART.md: Hướng dẫn nhanh"
echo "   - SETUP.md: Hướng dẫn chi tiết"
echo "   - README.md: Mô hình toán học"
echo "============================================================"
echo ""

