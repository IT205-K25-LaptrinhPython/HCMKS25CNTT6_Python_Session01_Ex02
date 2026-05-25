# *Dò luồng thực thi của chương trình (Trace code):
# Bước 1: Hệ thống in ra tiêu đề --- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---.
# Bước 2: Biến name_patient nhận giá trị chuỗi từ bàn phím
# Bước 3: Biến weight nhận giá trị từ bàn phím (ví dụ người dùng gõ 65.5).
# Bước 4: Hệ thống in ra các thông tin vừa nhập. Mọi thứ trên màn hình hiển thị bình thường vì 
# lệnh print có thể in được cả số lẫn chuỗi.
# Bước 5: Lệnh type(weight) được gọi để kiểm tra, trả về kết quả <class 'str'>.
# *Đặc điểm của hàm input() trong Python:
# Trong ngôn ngữ lập trình Python, hàm input() có nhiệm vụ đọc toàn bộ các ký tự mà người dùng gõ vào 
# từ bàn phím cho đến khi họ nhấn phím Enter. Đặc điểm cốt lõi của hàm này là nó luôn luôn trả về dữ
# liệu dưới định dạng chuỗi ký tự (string - str), bất kể người dùng có gõ các con số hay dấu chấm thập phân đi chăng nữa.
# *Nguyên nhân gốc rễ (Root Cause):
# Dữ liệu nhập là số (ví dụ 65.5) nhưng lại được lưu dưới dạng chuỗi vì lập trình viên trước đó đã gán trực 
# tiếp kết quả của hàm input() vào biến weight mà không thực hiện bất kỳ phép chuyển đổi nào. Do đó, hệ thống
# hiểu 65.5 là một đoạn văn bản (text) chứa

print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : " , name_patient)
print("Cân nặng đã nhập : " , weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu trữ là : " , type(weight))