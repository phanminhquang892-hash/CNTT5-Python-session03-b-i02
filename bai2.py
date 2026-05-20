"""
Giải thích lỗi:

Biến total_students dùng để lưu tổng số học viên
của từng chi nhánh.

Nhưng code cũ lại đặt:

total_students = 0

ở ngoài vòng lặp chi nhánh.

Điều này làm biến total_students không được reset
khi chuyển sang chi nhánh mới.

Ví dụ:

Chi nhánh 1:
30 + 25 + 28 = 83
=> total_students = 83

Sang Chi nhánh 2:
đáng lẽ phải tính:
20 + 22 + 18 = 60

Nhưng biến vẫn đang giữ 83,
nên chương trình cộng tiếp:

83 + 20 + 22 + 18 = 143

=> Kết quả bị cộng dồn giữa các chi nhánh.

Cách sửa:
Đặt:
total_students = 0

bên trong vòng lặp chi nhánh
để mỗi chi nhánh có một biến tổng riêng.
"""

branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    total_students = 0

    print(f"\nChi nhánh {branch}")

    for classroom in range(1, class_count + 1):

        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))

        total_students = total_students + student_count

    print(f"Chi nhánh {branch}: {total_students} học viên")
    
    
    