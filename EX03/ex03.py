"""
================================================================================

1. Phân tích cấu trúc chức năng:
   - Chức năng chính:
     + display_students(student_list): Nhập vào danh sách, in thông tin ra màn hình.
     + add_student(student_list): Nhập danh sách, kiểm tra trùng mã/trống tên rồi append dữ liệu mới.
     + update_score(student_list): Nhập danh sách, tìm kiếm theo mã học viên và chỉnh sửa điểm số trực tiếp.
     + evaluate_students(student_list): Nhập danh sách, tính điểm trung bình (ĐTB) và xếp loại tương ứng.
   - Hàm phụ trợ:
     + validate_score(score_input): Kiểm tra chuỗi nhập có ép kiểu sang số thực từ 0.0 đến 10.0 được không (Trả về True/False).
     + get_valid_score(prompt_msg): Vòng lặp bắt buộc nhập đúng điểm thực hợp lệ.
     + find_student_by_id(student_list, student_id): Trả về dictionary học viên hoặc None nếu không tồn tại.
     + get_rank(average_score): Trả về chuỗi xếp loại ("Giỏi", "Khá", "Trung bình", "Yếu").

2. Ý nghĩa của việc module hóa (Chia nhỏ thành các hàm):
   - Tái sử dụng (Reusability): Một hàm kiểm tra điểm (validate_score) dùng chung cho cả việc thêm mới lẫn cập nhật.
   - Dễ bảo trì (Maintainability): Khi thay đổi logic kiểm tra dữ liệu, chỉ cần sửa tại một hàm duy nhất.
   - Tăng độ đọc hiểu (Readability): Hàm điều hướng luồng chính (main) không bị rối mắt bởi các vòng lặp bắt lỗi nhập liệu nhỏ lẻ.
================================================================================
"""

def validate_score(score_input):
    try:
        score = float(score_input)
        if 0.0 <= score <= 10.0:
            return True
    except ValueError:
        pass
    return False


def get_valid_score(prompt_msg):
    while True:
        score_input = input(prompt_msg).strip()
        if validate_score(score_input):
            return float(score_input)
        else:
            print("Điểm không hợp lệ, phải là số từ 0 đến 10")


def find_student_by_id(student_list, student_id):
    for student in student_list:
        if student["student_id"] == student_id:
            return student
    return None


def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return

    print("\n--- DANH SÁCH HỌC VIÊN ---")
    for i, student in enumerate(student_list, 1):
        print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")


def add_student(student_list):
    print("\n--- THÊM HỌC VIÊN MỚI ---")

    while True:
        student_id = input("Nhập Mã Học Viên: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống, vui lòng nhập lại!")
            continue
        existing_student = find_student_by_id(student_list, student_id)
        if existing_student is not None:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name_input = input("Nhập Tên Học Viên: ").strip()
        if not name_input:
            print("Tên học viên không được để trống, vui lòng nhập lại!")
        else:
            name = name_input.title()
            break

    math_score = get_valid_score("Nhập Điểm Toán (0 - 10): ")
    english_score = get_valid_score("Nhập Điểm Anh (0 - 10): ")

    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")


def update_score(student_list):
    print("\n--- CẬP NHẬT ĐIỂM THI ---")
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()

    student = find_student_by_id(student_list, student_id)
    if student is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    print(f"Tìm thấy học viên: {student['name']}")
    new_math = get_valid_score("Nhập điểm Toán mới: ")
    new_english = get_valid_score("Nhập điểm Anh mới: ")

    student["math_score"] = new_math
    student["english_score"] = new_english
    print("Cập nhật điểm thi thành công!")


def evaluate_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return

    print("\n--- ĐÁNH GIÁ HỌC LỰC ---")
    for student in student_list:
        avg_score = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(avg_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {avg_score} | Xếp loại: {rank}")


def main():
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

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã học viên")
        print("4. Đánh giá học lực của toàn bộ học viên")
        print("5. Thoát chương trình")

        choice = input("Lựa chọn của bạn (1-5): ").strip()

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


if __name__ == "__main__":
    main()