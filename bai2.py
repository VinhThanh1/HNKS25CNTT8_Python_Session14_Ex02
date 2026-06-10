# 1 Phân tích lỗi

# Câu 1:
# total_points được khai báo bên ngoài hàm nên là biến toàn cục (global variable).

# Câu 2:
# Python thấy có phép gán:
# total_points = total_points + points_earned
# nên coi total_points bên trong hàm là biến cục bộ.
# Nhưng biến cục bộ này chưa được gán giá trị trước khi sử dụng,
# dẫn đến lỗi UnboundLocalError.

# Câu 3:
# Nếu chỉ đọc hoặc print(total_points) bên trong hàm mà không gán lại,
# chương trình sẽ không bị lỗi.

# Câu 4:
# Nếu muốn sửa trực tiếp biến toàn cục, dùng từ khóa:
# global total_points

# Câu 5:
# Cách clean code hơn là truyền tổng điểm cũ và điểm mới vào hàm,
# sau đó dùng return để trả về tổng điểm mới.


# 2 Source code đúng chuẩn (Cách 2)

def add_reward_points(current_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
    return current_points + points_earned


# Tổng điểm hiện tại của khách hàng
total_points = 100

# Khách mua hàng được thưởng 50 điểm
total_points = add_reward_points(total_points, 50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)