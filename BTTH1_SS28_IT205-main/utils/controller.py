from employee_package.model import BaseEmployee, Lecturer, AdmissionStaff, HybridManager, VietcombankCorporateService, TechcombankCorporateService

# --- HÀM TOÀN CỤC TRUNG GIAN ĐỂ CHỨNG MINH DUCK TYPING (BẪY EDGE CASE 4) ---
def execute_payroll(payment_service, employee, amount):
    try:
        # Gọi hành vi động bằng Duck Typing
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        # Bẫy Edge Case 4 nếu truyền một class "lạ" không liên thông kỹ thuật
        print("❌ Lỗi: Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")

# --- CHỨC NĂNG 1: TUYỂN DỤNG ---
def add_new_employee(employees_list: list):
    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer (Giảng viên chuyên trách)")
    print("2. Admission Staff (Nhân viên Tuyển sinh)")
    print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
    
    sub_choice = input("Chọn loại nhân sự (1-3): ").strip()
    if sub_choice not in ["1", "2", "3"]:
        print("❌ Lỗi: Lựa chọn phân hệ nhân sự không hợp lệ!")
        return None

    emp_id = input("Nhập mã nhân sự 10 ký tự: ").strip()
    emp_name = input("Nhập họ và tên: ").strip()

    try:
        if sub_choice == "1":
            new_emp = Lecturer(emp_id, emp_name)
            print("🟢 Tuyển dụng Giảng viên thành công!")
        elif sub_choice == "2":
            new_emp = AdmissionStaff(emp_id, emp_name)
            print("🟢 Tuyển dụng Nhân viên Tuyển sinh thành công!")
        else:
            new_emp = HybridManager(emp_id, emp_name)
            print("🟢 Tuyển dụng Nhân sự Hybrid thành công!")
        
        # Thiết lập số giờ làm việc ban đầu cho có dữ liệu chạy (Ví dụ: 160 tiếng)
        new_emp.working_hours = 160 
        employees_list.append(new_emp)
        print(f"Tên nhân sự: {new_emp.employee_name}")
        return new_emp

    except (ValueError, TypeError) as e:
        print(f"❌ Mã hoặc tên nhân sự không hợp lệ: {e}")
        return None

# --- CHỨC NĂNG 2: XEM THÔNG TIN & MRO ---
def display_info(current_employee):
    if current_employee is None:
        print("❌ Thất bại: Chưa có nhân sự nào active. Vui lòng chọn chức năng 1 trước!")
        return

    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print(f"Loại nhân sự: {current_employee.__class__.__name__}")
    print(f"Tổ chức: {current_employee.company_name}")
    print(f"Mã nhân sự: {current_employee.employee_id}")
    print(f"Họ và tên: {current_employee.employee_name}")
    print(f"Số giờ làm việc: {current_employee.working_hours} giờ")

    if hasattr(current_employee, "teaching_slots"):
        print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
    if hasattr(current_employee, "revenue_generated"):
        print(f"Doanh số mang về: {current_employee.revenue_generated:,} VND")
        
    print("\n--- THỨ TỰ KẾ THỪA (MRO CHAIN) ---")
    for cls in current_employee.__class__.__mro__:
        print(f" -> {cls.__name__}")

# --- CHỨC NĂNG 3: CẬP NHẬT ĐA HÌNH (CÔNG NHẬT & KPI) ---
def update_performance(current_employee):
    if current_employee is None:
        print("❌ Thất bại: Hệ thống chưa ghi nhận nhân sự active!")
        return

    print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
    print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
    print("2. Cập nhật tiến độ KPI / Doanh số mang về")
    
    choice = input("Chọn tác vụ (1-2): ").strip()
    
    if choice == "1":
        if hasattr(current_employee, "conduct_class"):
            current_employee.conduct_class()
            print("🟢 Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
            print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ.")
        else:
            print("❌ Thất bại: Chức năng này chỉ áp dụng cho người có phân hệ Giảng dạy!")
            
    elif choice == "2":
        try:
            val = float(input("Nhập giá trị doanh số hợp đồng / tiến độ kpi mới mang về: "))
            # Gọi hàm Đa hình hoàn toàn
            current_employee.update_kpi(val)
            print("🟢 Cập nhật KPI thành công!")
            if hasattr(current_employee, "revenue_generated"):
                print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,} VND.")
        except (ValueError, TypeError) as e:
            print(f"❌ Thất bại: {e}")

# --- CHỨC NĂNG 4: TỔNG HỢP QUỸ LƯƠNG ---
def summarize_salary(current_employee):
    if current_employee is None:
        print("❌ Thất bại: Hệ thống chưa ghi nhận nhân sự active!")
        return

    print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
    print(f"Nhân sự: {current_employee.employee_name} (Loại: {current_employee.__class__.__name__})")
    print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,} VND")
    print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")
    
    # Tính lương cứng
    base_pay = current_employee.working_hours * current_employee.base_salary_rate
    print(f"Lương cứng tính theo giờ: {base_pay:,} VND")
    
    # Tính lương tổng thực nhận (Đa hình)
    total_pay = current_employee.calculate_salary()
    bonus_pay = total_pay - base_pay
    
    print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {bonus_pay:,} VND")
    print(f"Tổng lương thực nhận tháng này: {total_pay:,} VND")

# --- CHỨC NĂNG 5: OVERLOADING GIỜ CÔNG ---
def compare_and_combine_hours(employees_list: list, current_employee):
    if current_employee is None:
        print("❌ Thất bại: Cần có nhân sự active (A) hiện tại!")
        return
        
    if len(employees_list) < 2:
        print("❌ Thất bại: Danh sách hệ thống phải có ít nhất 2 nhân sự để đối ứng!")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
    print(f"Nhân sự hiện tại (A): {current_employee.employee_name} (Giờ công: {current_employee.working_hours} giờ)")
    
    # Tìm nhân sự đối ứng B (khác mã với A)
    employee_b = None
    for emp in employees_list:
        if emp.employee_id != current_employee.employee_id:
            employee_b = emp
            break

    print(f"Chọn nhân sự đối ứng (B) từ danh sách: {employee_b.employee_id} ({employee_b.employee_name} - Giờ công: {employee_b.working_hours} giờ)")

    # Kiểm tra toán tử Overloading __lt__
    if current_employee < employee_b:
        print("\n[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A ÍT HƠN nhân sự B.")
    else:
        print("\n[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A LỚN HƠN HOẶC BẰNG nhân sự B.")

    # Kiểm tra toán tử Overloading __add__
    total_hours = current_employee + employee_b
    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")

# --- CHỨC NĂNG 6: THANH TOÁN (DUCK TYPING) ---
def pay_salary_gateway(current_employee):
    if current_employee is None:
        print("❌ Thất bại: Chưa có thông tin nhân sự nhận lương!")
        return

    print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
    print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
    print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
    
    bank_choice = input("Chọn cổng ngân hàng (1-2): ").strip()
    if bank_choice not in ["1", "2"]:
        print("❌ Lỗi: Cổng thanh toán không nằm trong liên kết liên thông!")
        return

    amount = current_employee.calculate_salary()
    
    # Khởi tạo cổng đối tác dựa trên duck typing
    service_gateway = VietcombankCorporateService() if bank_choice == "1" else TechcombankCorporateService()
    
    # Đưa qua hàm toàn cục để kích hoạt Duck Typing
    execute_payroll(service_gateway, current_employee, amount)