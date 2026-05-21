# (1) Phân tích và thiết kế giải pháp (Bắt buộc)

# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.

# Đề xuất giải pháp: Cách sử dụng vòng lặp, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.

# input Số lượng phòng học cần kiểm tra
#       Số hàng ghế của từng phòng
#       Số ghế trên mỗi hàng

# Giải pháp dùng vòng lặp lồng nhau để xử ký 
# luồng như sau : Nhập dữ liệu đầu vào -> kiểm tra dữ liệu -> đúng thì sẽ tiếp tục thực hiện vòng lặp , sai thoát và báo lỗi -> sau khi thực hiện vòng lặp in ra sơ đồ của lớp 


class_room = int(input("Nhập số lượng phòng học : "))
if class_room < 0:
    print("Số phòng không hợp lệ")
    exit()

for room in range(1,class_room + 1):
    print(f"Phòng học số {room}")
    seat = int(input("Nhập số chỗ ngồi: "))
    row = int(input("Nhập số hàng: "))
    if seat <= 0 or row <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue
    elif seat > 10 or row > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu ")
        break
    for room in range(1,class_room + 1):
        print(f"sơ đồ lớp {room}")
        for row_count in range(1,row +1):
            for seat_count in range(1,seat+1):
                print("*",end="")
            print()