import utils.controller as ctrl
from employee_package.model import BaseEmployee

def main():
    employees = []
    current_employee = None

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")

        choice_str = input("Chọn chức năng (1-7): ").strip()
        if not choice_str:
            print("[Lỗi]: Vui lòng nhập một số chức năng từ 1 đến 7!")
            continue

        try:
            user_choice = int(choice_str)
        except ValueError:
            print("[Lỗi]: Định dạng sai! Vui lòng chỉ nhập số nguyên.")
            continue

        # Điều phối luồng hành động bằng match-case
        match user_choice:
            case 1:
                # Tạo nhân viên mới và đặt làm current active
                emp = ctrl.add_new_employee(employees)
                current_employee = emp
            case 2:
                ctrl.display_info(current_employee)
            case 3:
                ctrl.update_performance(current_employee)
            case 4:
                ctrl.summarize_salary(current_employee)
            case 5:
                ctrl.compare_and_combine_hours(employees, current_employee)
            case 6:
                ctrl.pay_salary_gateway(current_employee)
            case 7:
                print("\nCảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
                break
            case _:
                print("[Lỗi]: Số nhập vào nằm ngoài phạm vi 1 đến 7.")

if __name__ == "__main__":
    # --- BẪY LỖI EDGE CASE 1: THỬ KHỞI TẠO LỚP TRỪU TƯỢNG TRỰC TIẾP ---
    try:
        print("🕵️ [Hệ thống kiểm tra An Toàn Core OOP]: Đang quét kiến trúc...")
        test_abstract = BaseEmployee("RKE1111111", "Test Abstract")
    except TypeError:
        print("✅ [Edge Case 1 Pass]: Ngăn chặn thành công việc tạo thực thể trực tiếp từ lớp trừu tượng BaseEmployee!")
    
    # Kích hoạt chương trình chính
    main()