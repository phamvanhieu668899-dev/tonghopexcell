import streamlit as st
import pandas as pd
import io
from datetime import datetime

# Kiểm tra và cài đặt openpyxl nếu cần
try:
    import openpyxl
except ImportError:
    st.error("⚠️ Thiếu thư viện 'openpyxl'. Vui lòng cài đặt bằng lệnh: pip install openpyxl")
    st.stop()

# Cấu hình trang
st.set_page_config(
    page_title="Tổng hợp dữ liệu Excel",
    page_icon="📊",
    layout="wide"
)

# Tiêu đề ứng dụng
st.title("📊 Ứng dụng tổng hợp dữ liệu Excel")
st.markdown("---")

# Sidebar cho upload files
st.sidebar.header("📁 Upload Files")
uploaded_files = st.sidebar.file_uploader(
    "Chọn các file Excel cần tổng hợp",
    type=['xlsx', 'xls'],
    accept_multiple_files=True
)

# Nút để sử dụng file demo
st.sidebar.markdown("---")
use_demo = st.sidebar.button("🔄 Sử dụng file demo có sẵn")

# Hàm để đọc và xử lý file Excel
def process_excel_file(file, file_name):
    """Đọc file Excel và trả về DataFrame"""
    try:
        # Chỉ định engine='openpyxl' cho file .xlsx
        if file_name.endswith('.xlsx'):
            df = pd.read_excel(file, engine='openpyxl')
        else:
            df = pd.read_excel(file)
        df['Nguồn_File'] = file_name
        return df, None
    except Exception as e:
        return None, str(e)

# Xử lý khi chọn sử dụng file demo
if use_demo:
    demo_files = ['demo_file_1.xlsx', 'demo_file_2.xlsx', 'demo_file_3.xlsx']
    import os
    
    demo_dataframes = []
    for demo_file in demo_files:
        if os.path.exists(demo_file):
            try:
                # Chỉ định engine='openpyxl' cho file .xlsx
                df = pd.read_excel(demo_file, engine='openpyxl')
                df['Nguồn_File'] = demo_file
                demo_dataframes.append(df)
            except Exception as e:
                error_msg = str(e)
                if 'openpyxl' in error_msg.lower():
                    st.sidebar.error(f"Lỗi đọc {demo_file}: Thiếu thư viện openpyxl. Vui lòng chạy: pip install openpyxl")
                else:
                    st.sidebar.error(f"Lỗi đọc {demo_file}: {error_msg}")
    
    if demo_dataframes:
        st.session_state['dataframes'] = demo_dataframes
        st.session_state['file_names'] = demo_files
        st.sidebar.success(f"Đã tải {len(demo_dataframes)} file demo!")
        st.rerun()

# Xử lý khi upload files
if uploaded_files:
    dataframes = []
    file_names = []
    errors = []
    
    for uploaded_file in uploaded_files:
        df, error = process_excel_file(uploaded_file, uploaded_file.name)
        if df is not None:
            dataframes.append(df)
            file_names.append(uploaded_file.name)
        else:
            errors.append(f"{uploaded_file.name}: {error}")
    
    if errors:
        st.error("Có lỗi xảy ra:")
        for error in errors:
            st.error(f"  - {error}")
    
    if dataframes:
        st.session_state['dataframes'] = dataframes
        st.session_state['file_names'] = file_names

# Hiển thị kết quả
if 'dataframes' in st.session_state and st.session_state['dataframes']:
    dataframes = st.session_state['dataframes']
    file_names = st.session_state['file_names']
    
    # Tab để hiển thị thông tin
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Tổng hợp", "📊 Thống kê", "👁️ Xem từng file", "💾 Tải xuống"])
    
    with tab1:
        st.header("Dữ liệu tổng hợp")
        
        # Tổng hợp dữ liệu
        combined_df = pd.concat(dataframes, ignore_index=True)
        
        # Hiển thị thông tin tổng quan
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Tổng số dòng", len(combined_df))
        with col2:
            st.metric("Tổng số cột", len(combined_df.columns))
        with col3:
            st.metric("Số file", len(dataframes))
        with col4:
            st.metric("Dòng trung bình/file", f"{len(combined_df)/len(dataframes):.1f}")
        
        st.markdown("---")
        
        # Hiển thị bảng dữ liệu
        st.subheader("Bảng dữ liệu tổng hợp")
        st.dataframe(combined_df, use_container_width=True, height=400)
        
        # Lưu vào session state để dùng ở tab khác
        st.session_state['combined_df'] = combined_df
    
    with tab2:
        st.header("Thống kê dữ liệu")
        
        if 'combined_df' in st.session_state:
            combined_df = st.session_state['combined_df']
            
            # Thống kê theo nguồn file
            st.subheader("📁 Số dòng theo từng file")
            file_counts = combined_df['Nguồn_File'].value_counts()
            st.bar_chart(file_counts)
            
            # Hiển thị bảng thống kê
            stats_df = pd.DataFrame({
                'File': file_counts.index,
                'Số dòng': file_counts.values
            })
            st.dataframe(stats_df, use_container_width=True)
            
            # Thống kê các cột số
            st.subheader("📈 Thống kê các cột số")
            numeric_cols = combined_df.select_dtypes(include=['int64', 'float64']).columns
            if len(numeric_cols) > 0:
                # Loại bỏ cột Nguồn_File nếu có
                numeric_cols = [col for col in numeric_cols if col != 'Nguồn_File']
                if len(numeric_cols) > 0:
                    st.dataframe(combined_df[numeric_cols].describe(), use_container_width=True)
                else:
                    st.info("Không có cột số để thống kê")
            else:
                st.info("Không có cột số trong dữ liệu")
    
    with tab3:
        st.header("Xem chi tiết từng file")
        
        selected_file = st.selectbox(
            "Chọn file để xem:",
            file_names
        )
        
        if selected_file:
            file_index = file_names.index(selected_file)
            df = dataframes[file_index]
            
            st.subheader(f"File: {selected_file}")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Số dòng", len(df))
            with col2:
                st.metric("Số cột", len(df.columns))
            
            st.markdown("---")
            st.dataframe(df, use_container_width=True)
            
            st.subheader("Các cột trong file:")
            st.write(", ".join(df.columns.tolist()))
    
    with tab4:
        st.header("Tải file tổng hợp")
        
        if 'combined_df' in st.session_state:
            combined_df = st.session_state['combined_df']
            
            # Tạo file Excel trong memory
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                combined_df.to_excel(writer, index=False, sheet_name='Tổng hợp')
            
            output.seek(0)
            
            # Tên file với timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"combined_data_{timestamp}.xlsx"
            
            st.download_button(
                label="📥 Tải file Excel tổng hợp",
                data=output.getvalue(),
                file_name=filename,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )
            
            st.success("✅ File đã sẵn sàng để tải xuống!")
            st.info(f"File sẽ có tên: {filename}")

else:
    # Hiển thị hướng dẫn khi chưa có file
    st.info("👈 Vui lòng upload các file Excel ở sidebar bên trái hoặc sử dụng file demo")
    
    st.markdown("""
    ### Hướng dẫn sử dụng:
    1. **Upload files**: Chọn các file Excel (.xlsx, .xls) từ máy tính của bạn
    2. **Sử dụng file demo**: Nhấn nút "Sử dụng file demo có sẵn" để test với dữ liệu mẫu
    3. **Xem kết quả**: Dữ liệu sẽ được tự động tổng hợp và hiển thị
    4. **Tải xuống**: Vào tab "Tải xuống" để tải file Excel đã tổng hợp
    
    ### Tính năng:
    - ✅ Tổng hợp nhiều file Excel cùng lúc
    - ✅ Tự động thêm cột "Nguồn_File" để theo dõi nguồn dữ liệu
    - ✅ Xem trước dữ liệu từng file
    - ✅ Thống kê và biểu đồ
    - ✅ Tải file tổng hợp về máy
    """)

