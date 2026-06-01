# Input : branch_count (int): số lượng chi nhánh :mỗi chi nhánh có 2 lớp học : Với mỗi lớp:
# student_count (int): số học viên đi học.
# Output: nhập số học viên của từng lớp: nếu số học viên ≥ 20
#   =>Chi nhánh X - Lớp Y: Lớp học ổn định
# Nếu 0 < số học viên < 20
#   =>Chi nhánh X - Lớp Y: Lớp cần được nhắc nhở theo dõi
# Nếu số học viên = 0
#   =>Lớp vắng toàn bộ Bỏ qua kiểm tra trạng thái
# Nếu số học viên < 0
#   =>Số học viên không hợp lệ Vui lòng nhập lại

# giải pháp :Nhập số lượng chi nhánh:
# Duyệt từng chi nhánh:Mỗi chi nhánh có 2 lớp
# Nhập số học viên
# Sử dụng vòng lặp while True để kiểm tra dữ liệu:
# Nếu âm => báo lỗi và nhập lại
# Nếu hợp lệ => thoát vòng lặp
# Đánh giá lớp học:student_count == 0 =>bỏ qua đánh giá
# student_count >= 20 =>lớp học ổn định
# 0 < student_count < 20 =>lớp cần được nhắc nhở theo dõi

# Pseudocode :
# Nhập branch_count
# Lặp branch từ 1 đến branch_count
#   In tên chi nhánh
#   Lặp classroom từ 1 đến 2
#           Nhập student_count
#           Nếu student_count < 0
#               In thông báo lỗi
#               Nhập lại
#           Ngược lại
#               Thoát vòng lặp
#       Nếu student_count == 0
#           In lớp vắng toàn bộ
#           Continue
#       Nếu student_count >= 20
#           In lớp học ổn định
#       Ngược lại
#           In lớp cần được nhắc nhở theo dõi

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}:")
    for classroom in range(1, 3):

        while True:
            student_count = int(
                input(f"Nhập số học viên đi học của lớp {classroom}: "))
            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break

        if student_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if student_count >= 20:
            print(f"Chi nhánh {branch} - Lớp {classroom}: ""Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch} - Lớp {classroom}: ""Lớp cần được nhắc nhở theo dõi")