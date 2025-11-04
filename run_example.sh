#!/bin/bash

# Script demo chạy optimizer

echo "Ví dụ 1: Mode 1 - Maximize TOI"
echo "=============================="
python3 optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 1

echo ""
echo ""
echo "Ví dụ 2: Mode 2 - Minimize nhân sự với TOI >= 150"
echo "=================================================="
python3 optimizer.py "Bai toan phan bo toi uu dinh bien cho cac CN.xlsx" 2 150

