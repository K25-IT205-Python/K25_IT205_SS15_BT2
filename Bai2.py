''' Phân tích lỗi:
 1. Biến total_points khai báo ở dòng 2 là biến toàn cục (Global) vì nằm ngoài hàm.
 2. Lỗi UnboundLocalError xảy ra vì trong hàm có phép gán total_points = total_points + points_earned,
    Python mặc định coi total_points là biến cục bộ mới, nhưng chưa được gán giá trị ban đầu.
 3. Nếu chỉ đọc (print) biến total_points trong hàm thì không lỗi, vì không có phép gán.
 4. Cách sửa 1: dùng từ khóa global để báo cho Python rằng đang sử dụng biến toàn cục.
    Ví dụ: global total_points
 5. Cách sửa 2 (clean code hơn): viết hàm nhận tổng điểm cũ và điểm mới làm tham số,
    sau đó return tổng điểm mới thay vì can thiệp trực tiếp vào biến toàn cục.
'''
# Sửa code :
def add_reward_points(current_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
    return current_points + points_earned

total_points = 100
total_points = add_reward_points(total_points, 50)

print("Tổng điểm hiện tại của khách hàng:", total_points)