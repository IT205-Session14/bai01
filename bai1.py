# Quan sát dòng gọi hàm, giá trị 15000 và 0.1 đang được gán cho tham số nào
# Dựa theo cú pháp định nghĩa hàm def calculate_final_price(price, discount, shipping_fee):
# Việc gọi hàm calculate_final_price(100000, 15000, 0.1) (truyền theo vị trí - Positional Arguments) đã khiến hệ thống gán tuần tự từ trái sang phải:
# Giá trị 15000 bị gán nhầm cho tham số discount (Tỉ lệ giảm giá).
# Giá trị 0.1 bị gán nhầm cho tham số shipping_fee (Phí ship).
# Công thức toán học bị sai lệch như thế nào khiến kết quả in ra là một số âm?
# Bởi vì gán sai tham số, công thức gốc total = price - (price * discount) + shipping_fee đã bị máy tính thực thi thành:
# total = 100000 - (100000 * 15000) + 0.1
# Phép nhân bên trong ngoặc vô tình tạo ra một con số khổng lồ: 100000 * 15000 = 1,500,000,000 (1.5 tỷ).
# Việc lấy 100 ngàn đồng trừ đi 1.5 tỷ đồng chắc chắn sẽ tạo ra kết quả âm: -1499999999.9.
# Vì sao dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError?
# Lỗi TypeError: unsupported operand type(s) for +: 'NoneType' and 'int' xảy ra vì chương trình đang cố gắng lấy một biến rỗng không mang kiểu số (NoneType) để thực hiện phép cộng với một số nguyên là 5000 (int). Máy tính không thể làm toán với dữ liệu rỗng.
# Biến order_total đang mang giá trị gì? Tại sao nó lại mang giá trị đó?
# Biến order_total đang mang giá trị None.
# Lý do: Hàm calculate_final_price ở trên không hề có từ khóa return. Theo quy tắc của Python, khi một hàm kết thúc mà không hoàn trả giá trị nào, hệ thống sẽ mặc định trả về None. Khi gọi lệnh order_total = calculate_final_price(...), biến order_total đã đứng ra "hứng" cái kết quả rỗng đó.
# Sự khác biệt giữa việc dùng print(total) và return total trong hàm là gì?
# print(total): Chỉ có tác dụng xuất dữ liệu ra màn hình Console để con người nhìn thấy bằng mắt. Hệ thống bộ nhớ không lưu trữ lại giá trị này, dẫn đến đứt gãy luồng dữ liệu (Data pipeline).
# return total: Chấm dứt hàm và đẩy kết quả tính toán (total) ra bên ngoài bộ nhớ hệ thống. Nhờ đó, các biến khác (như order_total) mới có thể lưu trữ lại con số này để tiếp tục thực hiện các phép toán phía sau (như cộng thêm 5000).
# Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả chính xác?
# Cần thực hiện đồng thời 2 bước sửa đổi
# Bên trong hàm: Phải xóa bỏ (hoặc comment lại) lệnh print("Đã tính xong...", total) và thay bằng lệnh return total ở cuối hàm.
# Vị trí gọi hàm: Phải sắp xếp lại đối số truyền vào cho đúng thứ tự tham số (price, discount, shipping_fee) thành: calculate_final_price(100000, 0.1, 15000).
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000
print(f"Khách hàng cần thanh toán: {final_payment}")