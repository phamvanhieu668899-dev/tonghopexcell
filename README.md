# 📊 Ứng dụng tổng hợp dữ liệu Excel với Streamlit

Ứng dụng web để tổng hợp dữ liệu từ nhiều file Excel thành một file duy nhất.

## 🚀 Cài đặt

1. Cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
```

## 💻 Chạy ứng dụng

### Chạy ứng dụng Streamlit (Web App):
```bash
streamlit run app.py
```

Ứng dụng sẽ tự động mở trong trình duyệt tại địa chỉ: `http://localhost:8501`

### Chạy script Python thông thường:
```bash
python3 combine_excel.py
```

## 📖 Hướng dẫn sử dụng

### Sử dụng Web App (Streamlit):

1. **Upload files**: 
   - Chọn các file Excel (.xlsx, .xls) từ máy tính
   - Hoặc nhấn nút "Sử dụng file demo có sẵn" để test

2. **Xem kết quả**:
   - Tab "Tổng hợp": Xem toàn bộ dữ liệu đã tổng hợp
   - Tab "Thống kê": Xem biểu đồ và thống kê
   - Tab "Xem từng file": Xem chi tiết từng file riêng lẻ
   - Tab "Tải xuống": Tải file Excel đã tổng hợp về máy

### Tính năng:

- ✅ Upload và tổng hợp nhiều file Excel cùng lúc
- ✅ Tự động thêm cột "Nguồn_File" để theo dõi nguồn dữ liệu
- ✅ Xem trước dữ liệu với giao diện đẹp
- ✅ Thống kê và biểu đồ trực quan
- ✅ Tải file tổng hợp về máy với timestamp

## 📁 Cấu trúc file

```
.
├── app.py                  # Ứng dụng Streamlit (Web App)
├── combine_excel.py        # Script Python thông thường
├── requirements.txt        # Danh sách thư viện cần thiết
├── demo_file_1.xlsx        # File demo 1
├── demo_file_2.xlsx        # File demo 2
├── demo_file_3.xlsx        # File demo 3
└── README.md              # File hướng dẫn này
```

## 🛠️ Công nghệ sử dụng

- **Streamlit**: Framework để tạo web app
- **Pandas**: Xử lý và phân tích dữ liệu
- **OpenPyXL**: Đọc/ghi file Excel

## 📝 Lưu ý

- File tổng hợp sẽ tự động thêm cột "Nguồn_File" để đánh dấu nguồn dữ liệu
- Tất cả các file Excel sẽ được kết hợp theo chiều dọc (vertical concatenation)
- Nếu các file có cấu trúc cột khác nhau, pandas sẽ tự động xử lý

