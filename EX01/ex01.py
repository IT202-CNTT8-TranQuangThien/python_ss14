"""
================================================================================

1. Lỗi truyền sai thứ tự tham số (Positional Arguments):
   - Khi gọi: calculate_final_price(100000, 15000, 0.1)
   - Kết quả: 15000 (phí ship) bị gán nhầm vào discount, và 0.1 bị gán vào shipping_fee.
   - Hậu quả: Phép tính biến thành 100000 - (100000 * 15000) + 0.1, tạo ra số âm
     khổng lồ (-1,499,999,999.9).

2. Lỗi thiếu lệnh 'return' gây sập hệ thống (TypeError):
   - Hàm cũ chỉ dùng print() để hiển thị chứ không có từ khóa 'return'.
   - Trong Python, hàm không có return sẽ mặc định trả về giá trị 'None'.
   - Do đó, biến order_total = None. Khi chạy đến dòng (order_total + 5000),
     hệ thống bị crash do không thể cộng kiểu 'NoneType' với số nguyên 'int'.

3. Phân biệt bản chất giữa print() và return:
   - print(): Chỉ hiển thị kết quả lên màn hình, không thể lấy kết quả đó để tính toán tiếp.
   - return: Trả giá trị về nơi gọi hàm, giúp gán được vào biến để thực hiện các logic sau đó.

Khắc phục: Đổi print thành return bên trong hàm và truyền đúng thứ tự đối số khi gọi.
================================================================================
"""

# Hàm tính tổng tiền đơn hàng chuẩn (Sử dụng return để trả kết quả về)
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm và TRUYỀN ĐÚNG THỨ TỰ tham số: (price, discount, shipping_fee)
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng đã nhận từ hàm
final_payment = order_total + 5000

# In ra kết quả thanh toán duy nhất theo yêu cầu
print("Khách hàng cần thanh toán:", final_payment)