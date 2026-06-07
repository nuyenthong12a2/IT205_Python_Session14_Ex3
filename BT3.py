# Phân tích và giải pháp 
# Validate_score (score_points)
# Input : Một chuỗi ký tự (str) do người dùng nhập từ bàn phím 
# Output : Trả về một tuple (True, float_price) nếu chuỗi có thể chuỗi đổi thành số thực và nằm trong khoảnh [0.0,10.0]. Ngược lại ,trả về (False,0)

# find_student_by_id(student_list,student_id)
# Input : Student_list (mảng các dict học viên) và student_id (str) cần tìm
# Output: Trả về index (kiểu int) của học viên đó trong list nếu tìm thấy . Trả về -1 nếu không tồn tại . Dùng index sẽ cập nhật lẫn kiểm tra trùng mã

# Get_rank (average_score)
# Input: Điểm trung bình (float)
# Output: Một chuỗi (str) tương ứng với xếp : "Giỏi", "Khá", "Trung bình" hoặc "Yếu"

# Các hàm nghiệp vụ chính (Main Features)
# display_students(student_list): Nhận vào danh sách ,duyệt qua và in thông tin . không return 
# add_student(student_list): Nhận vào danh sách, thực hiện nhập liệu, chuẩn hóa, validate và dùng .append() để thêm trực tiếp phần tử mới vào list. Không cần return vì list trong Python là mutable (kiểu tham chiếu).

# update_score(student_list): Nhận vào danh sách, tìm kiếm qua ID, nếu thấy thì cho phép nhập và cập nhật đè điểm số trực tiếp vào dict nằm trong list.

# evaluate_students(student_list): Nhận vào danh sách, tính điểm trung bình, gọi hàm get_rank để lấy xếp loại và hiển thị.

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

# ==============================================================================
# 1. CÁC HÀM PHỤ TRỢ (HELPER FUNCTIONS)
# ==============================================================================

def validate_score(score_input):
    """
    Kiểm tra điểm nhập vào có hợp lệ hay không (phải là số và từ 0 đến 10).
    Trả về: (True, float_value) nếu hợp lệ, (False, 0) nếu không hợp lệ.
    """
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True, score
        else:
            return False, 0
    except ValueError:
        return False, 0

def find_student_by_id(student_list, student_id):
    """
    Tìm kiếm học viên theo ID trong danh sách.
    Trả về: vị trí index (int) nếu tìm thấy, ngược lại trả về -1.
    """
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return -1

def get_rank(average_score):
    """
    Xếp loại học lực dựa trên điểm trung bình.
    """
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"



def display_menu():
    """Hiển thị giao diện menu của hệ thống."""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")
    print("====================================================")

def display_students(student_list):
    """Chức năng 1: Hiển thị toàn bộ danh sách học viên hiện có."""
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return

    print("\n--- DANH SÁCH HỌC VIÊN ---")
    for i, student in enumerate(student_list, 1):
        print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']:<15} | Toán: {student['math_score']:<4} | Anh: {student['english_score']}")

def add_student(student_list):
    """Chức năng 2: Thêm một học viên mới vào hệ thống kèm validate chặt chẽ."""
    print("\n--- THÊM HỌC VIÊN MỚI ---")
    
   
    while True:
        s_id = input("Nhập mã học viên: ").strip().upper()
        if not s_id:
            print("Mã học viên không được để trống!")
            continue
        if find_student_by_id(student_list, s_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if not name:
            print("Tên học viên không được để trống hoặc chỉ chứa khoảng trắng! Vui lòng nhập lại.")
        else:
            break

  
    while True:
        math_input = input("Nhập Điểm Toán: ").strip()
        is_valid, math_score = validate_score(math_input)
        if is_valid:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

   
    while True:
        english_input = input("Nhập Điểm Anh: ").strip()
        is_valid, english_score = validate_score(english_input)
        if is_valid:
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

   
    new_student = {
        "student_id": s_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(new_student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    """Chức năng 3: Cập nhật điểm của học viên dựa trên mã ID."""
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    s_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    
    index = find_student_by_id(student_list, s_id)
    if index == -1:
        print(f"Không tìm thấy học viên mang mã {s_id}!")
        return

    student = student_list[index]
    print(f"Tìm thấy học viên: {student['name']} (Mã: {student['student_id']})")

    while True:
        math_input = input("Nhập điểm Toán mới: ").strip()
        is_valid, new_math = validate_score(math_input)
        if is_valid:
            student["math_score"] = new_math
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

   
    while True:
        english_input = input("Nhập điểm Anh mới: ").strip()
        is_valid, new_english = validate_score(english_input)
        if is_valid:
            student["english_score"] = new_english
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10. Vui lòng nhập lại!")

    print(f"Cập nhật điểm thành công cho học viên {student['name']}!")

def evaluate_students(student_list):
    """Chức năng 4: Tính điểm trung bình và hiển thị xếp loại."""
    if not student_list:
        print("Danh sách học viên trống, không thể đánh giá học lực.")
        return

    print("\n--- ĐÁNH GIÁ HỌC LỰC HỌC VIÊN ---")
    for student in student_list:
        avg_score = (student["math_score"] + student["english_score"]) / 2
        # Làm tròn điểm trung bình đến 2 chữ số thập phân cho đẹp
        avg_score = round(avg_score, 2)
        rank = get_rank(avg_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']:<15} | ĐTB: {avg_score:<5} | Xếp loại: {rank}")


def main():
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            evaluate_students(students)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
          
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# Chạy chương trình
if __name__ == "__main__":
    main()