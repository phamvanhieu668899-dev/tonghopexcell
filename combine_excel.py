import pandas as pd
import os

# Danh sách các file Excel cần tổng hợp
excel_files = ['demo_file_1.xlsx', 'demo_file_2.xlsx', 'demo_file_3.xlsx']

# Danh sách để lưu trữ các DataFrame
dataframes = []

print("Đang đọc các file Excel...")
print("-" * 50)

# Đọc từng file Excel
for file in excel_files:
    if os.path.exists(file):
        try:
            # Đọc file Excel (đọc sheet đầu tiên, có thể điều chỉnh nếu cần)
            # Chỉ định engine='openpyxl' cho file .xlsx
            if file.endswith('.xlsx'):
                df = pd.read_excel(file, engine='openpyxl')
            else:
                df = pd.read_excel(file)
            
            # Thêm cột để đánh dấu nguồn file
            df['Nguồn_File'] = file
            
            dataframes.append(df)
            
            print(f"✓ Đã đọc {file}: {len(df)} dòng, {len(df.columns)} cột")
            print(f"  Các cột: {', '.join(df.columns.tolist())}")
        except Exception as e:
            print(f"✗ Lỗi khi đọc {file}: {str(e)}")
    else:
        print(f"✗ Không tìm thấy file: {file}")

print("-" * 50)

# Kiểm tra xem có dữ liệu nào không
if len(dataframes) == 0:
    print("Không có dữ liệu để tổng hợp!")
else:
    # Tổng hợp dữ liệu
    # Sử dụng concat để kết hợp các DataFrame
    # ignore_index=True để đánh số lại index
    combined_df = pd.concat(dataframes, ignore_index=True)
    
    print(f"\nTổng hợp dữ liệu:")
    print(f"Tổng số dòng: {len(combined_df)}")
    print(f"Tổng số cột: {len(combined_df.columns)}")
    print(f"\nCác cột trong file tổng hợp:")
    for col in combined_df.columns:
        print(f"  - {col}")
    
    # Lưu file tổng hợp
    output_file = 'combined_data.xlsx'
    combined_df.to_excel(output_file, index=False)
    print(f"\n✓ Đã lưu file tổng hợp: {output_file}")
    
    # Hiển thị một vài dòng đầu tiên để xem kết quả
    print(f"\nXem trước dữ liệu tổng hợp (5 dòng đầu):")
    print(combined_df.head().to_string())
    
    # Thống kê theo nguồn file
    print(f"\nThống kê theo nguồn file:")
    print(combined_df['Nguồn_File'].value_counts())

