"""
================================================================================

1. Bản chất của biến 'total_points' ở dòng 2:
   - Là biến toàn cục (Global Variable) vì nó được khai báo ở cấp độ cao nhất 
     của file script, nằm ngoài tất cả các hàm.

2. Nguyên nhân gây lỗi 'UnboundLocalError':
   - Trong Python, nếu một biến có hành vi gán giá trị (bằng dấu `=`) ở bất kỳ
     đâu trong hàm, Python sẽ tự động gắn nhãn biến đó là biến cục bộ (Local).
   - Ở dòng lệnh cũ `total_points = total_points + points_earned`, phép gán khiến
     Python coi total_points là biến cục bộ. Tuy nhiên, ở vế phải, chương trình
     lại đòi đọc giá trị của nó để cộng khi nó chưa hề được khởi tạo trong hàm.
     Dẫn đến lỗi truy cập biến trước khi gán giá trị.

3. Quy tắc Đọc vs Ghi biến toàn cục:
   - Chỉ ĐỌC (Ví dụ: print): KHÔNG lỗi. Python cho phép đọc tự do biến toàn cục.
   - GHI/SỬA (Ví dụ: gán `=`): SẼ lỗi nếu không khai báo từ khóa `global`.

4. Giải pháp khắc phục (Clean Code):
   - Thay vì dùng từ khóa `global` (dễ làm rối loạn dữ liệu khi hệ thống lớn lên),
     thiết kế hàm theo dạng Pure Function: Nhận điểm cũ qua tham số đầu vào và
     dùng lệnh `return` để trả điểm mới ra ngoài cho chương trình chính tự cập nhật.
================================================================================
"""

# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100


# Hàm cộng điểm thưởng (Không can thiệp trực tiếp vào biến toàn cục)
def add_reward_points(current_points, points_earned):
    new_points = current_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return new_points  # Trả về kết quả mới sau khi cộng


# Khách mua hàng được thưởng 50 điểm
# Cập nhật lại biến toàn cục bằng cách gán giá trị trả về của hàm
total_points = add_reward_points(total_points, 50)

# In ra kết quả cuối cùng
print("Tổng điểm hiện tại của khách hàng:", total_points)