#1 Phân tích lỗi: 
# transaction.strip() không thay đổi định dạng khi gọi vì strip() chỉ là phương thức dùng để thay đổi định dạng hiển thị của một chuỗi chứ không làm thay đổi phần tử gốc
# chuỗi giao dịch thực tế được phân tách bằng ký tự "|"
# transaction.split("-") là sai vì trong chuỗi ký tự các phần tử 
# sau khi tách sai delimiter dữ liệu trong part bị lệch vì trong chuỗi không có ký tự '-'
#cần strip() lại sau khi split() vì sau khi xóa sẽ để lại khoảng trắng mỗi phần nên cần strip lại để xóa khoảng trắng
#cần chuyển amount từ dạng ký tự sang dạng số vì để có thể tương tác hoặc tính toán trực tiếp các số , nếu không chuyển thành dạng số hệ thống sẽ không thể tính toán được
#2 sửa lại
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid"

transaction_strip =transaction.strip()
parts = transaction. split("|")
student_name = parts[0].title()
course_code = parts [1]
amount = parts [2]
status = parts[3].upper()

print( "Học viên:", student_name)
print( "Khóa học:", course_code)
print("Sô tiên:", int(amount), "VND")

print("Trang thái:", status)