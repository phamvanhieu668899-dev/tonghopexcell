#!/usr/bin/env python3
"""
Script kiểm tra các thư viện cần thiết
"""

import sys

def check_dependency(module_name, install_command):
    """Kiểm tra xem module có được cài đặt không"""
    try:
        __import__(module_name)
        print(f"✓ {module_name} đã được cài đặt")
        return True
    except ImportError:
        print(f"✗ {module_name} chưa được cài đặt")
        print(f"  Chạy lệnh: {install_command}")
        return False

print("Đang kiểm tra các thư viện cần thiết...")
print("-" * 50)

all_ok = True

# Kiểm tra pandas
if not check_dependency('pandas', 'pip install pandas'):
    all_ok = False

# Kiểm tra openpyxl
if not check_dependency('openpyxl', 'pip install openpyxl'):
    all_ok = False

# Kiểm tra streamlit
if not check_dependency('streamlit', 'pip install streamlit'):
    all_ok = False

print("-" * 50)

if all_ok:
    print("\n✅ Tất cả các thư viện đã được cài đặt!")
    print("\nBạn có thể chạy ứng dụng bằng lệnh:")
    print("  streamlit run app.py")
else:
    print("\n⚠️  Vui lòng cài đặt các thư viện còn thiếu trước khi chạy ứng dụng.")
    print("\nHoặc cài đặt tất cả bằng lệnh:")
    print("  pip install -r requirements.txt")
    sys.exit(1)

