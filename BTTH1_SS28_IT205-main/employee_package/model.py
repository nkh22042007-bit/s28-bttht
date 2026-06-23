from __future__ import annotations
from abc import ABC, abstractmethod

# =========================================================================
# 2.1. ABSTRACT BASE CLASS: BaseEmployee
# =========================================================================


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000  # Mức lương cơ sở quy định

    def __init__(self, employee_id: str, employee_name: str):
        self.employee_id = self.validate_employee_code(employee_id)
        self.employee_name = self.validate_string(employee_name)
        self.__working_hours = 0

    @property
    def working_hours(self):
        return self.__working_hours

    @working_hours.setter
    def working_hours(self, value):
        # Đã sửa lỗi chính tả validate_numberI
        validated_value = self.validate_number(value)
        if validated_value < 0:
            raise ValueError("Số giờ làm việc không được phép là số âm!")
        self.__working_hours = validated_value

    @abstractmethod
    def calculate_salary(self) -> float:
        pass

    # Đã bổ sung abstractmethod update_kpi theo đúng barem đề bài
    @abstractmethod
    def update_kpi(self, progress: int | float):
        pass

    def _increase_working_hours(self, amount):
        self.__working_hours += self.validate_number(amount)

    def _decrease_working_hours(self, amount):
        self.__working_hours -= self.validate_number(amount)

    # --- OPERATOR OVERLOADING (BẪY EDGE CASE 3) ---
    def __add__(self, other) -> float:
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return float(self.__working_hours + other.__working_hours)

    def __lt__(self, other) -> bool:
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.__working_hours < other.__working_hours

    @staticmethod
    def format_string(string: str) -> str:
        return " ".join(string.split())

    @staticmethod
    def validate_employee_code(emp_code: str) -> str:
        if not isinstance(emp_code, str):
            raise TypeError("Kiểu dữ liệu phải là chuỗi!")

        clean_emp_code = emp_code.replace(" ", "").upper()

        if len(clean_emp_code) != 10:
            raise ValueError("Mã nhân viên phải gồm đúng 10 ký tự!")
        if not clean_emp_code.startswith("RKE"):
            raise ValueError("Mã nhân viên phải bắt đầu bằng RKE!")
        if not clean_emp_code[3:].isdigit():
            raise ValueError("7 ký tự sau của mã nhân viên phải là số!")
        return clean_emp_code

    @staticmethod
    def validate_number(number: int | float) -> int | float:
        if not isinstance(number, (float, int)):
            raise TypeError("Kiểu dữ liệu phải là số thực hoặc số nguyên!")
        return number

    @staticmethod
    def validate_string(string: str) -> str:
        if not isinstance(string, str):
            raise TypeError("Họ tên phải là kiểu chuỗi!")

        format_str = BaseEmployee.format_string(string)
        clean_str = format_str.replace(" ", "")

        # isalpha hỗ trợ tốt ký tự chữ cái tiếng Việt cơ bản
        if not clean_str.isalpha():
            raise ValueError("Tên không được chứa số hoặc kí tự đặc biệt!")
        return format_str.title()

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        validate_rate = cls.validate_number(new_rate)
        cls.base_salary_rate = validate_rate


# =========================================================================
# 2.2. SUBCLASS 1: Lecturer
# =========================================================================
class Lecturer(BaseEmployee):

    def __init__(self, employee_id, employee_name):
        super().__init__(employee_id, employee_name)
        self.__teaching_slots = 0

    @property
    def teaching_slots(self) -> int:
        return self.__teaching_slots

    @teaching_slots.setter
    def teaching_slots(self, value):
        validated_value = self.validate_number(value)
        if validated_value < 0:
            raise ValueError("Số ca dạy không được phép nhỏ hơn 0!")
        self.__teaching_slots = validated_value

    def calculate_salary(self) -> float:
        return float((self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000))

    def update_kpi(self, progress: int | float):
        # BẪY EDGE CASE 2: Kiểm duyệt số liệu kpi đầu vào
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        print(
            f"📈 [Lecturer KPI]: Ghi nhận hoàn thành thêm {progress}% khung chương trình.")

    def conduct_class(self):
        self.teaching_slots += 1
        self._increase_working_hours(2)


# =========================================================================
# 2.3. SUBCLASS 2: AdmissionStaff
# =========================================================================
class AdmissionStaff(BaseEmployee):

    def __init__(self, employee_id, employee_name):
        super().__init__(employee_id, employee_name)
        self.__revenue_generated = 0
        self.kpi_target = 100000000  # Đã gán chỉ tiêu mặc định như đề bài yêu cầu

    @property
    def revenue_generated(self) -> int | float:
        return self.__revenue_generated

    @revenue_generated.setter
    def revenue_generated(self, value):
        validated_value = self.validate_number(value)
        if validated_value < 0:
            raise ValueError("Doanh số mang về không được phép nhỏ hơn 0!")
        self.__revenue_generated = validated_value

    def calculate_salary(self) -> float:
        return float((self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05))

    def update_kpi(self, progress: int | float):
        # BẪY EDGE CASE 2
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.revenue_generated += progress


# =========================================================================
# 2.4. MULTIPLE INHERITANCE SUBCLASS: HybridManager (Đa kế thừa & MRO)
# =========================================================================
class HybridManager(Lecturer, AdmissionStaff):

    def __init__(self, employee_id, employee_name):
        super().__init__(employee_id, employee_name)

    def calculate_salary(self) -> float:
        # Tích hợp cơ chế tính toán lương cứng của Lecturer và hoa hồng từ AdmissionStaff
        base_salary_lecturer = Lecturer.calculate_salary(self)
        rose_bonus = self.revenue_generated * 0.05
        return float(base_salary_lecturer + rose_bonus)

    def update_kpi(self, progress: int | float):
        # BẪY EDGE CASE 2
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        # Tích hợp đồng thời: Vừa tăng doanh số cho nhánh Tuyển sinh, vừa chạy kpi của Giảng viên
        AdmissionStaff.update_kpi(self, progress)
        Lecturer.update_kpi(self, progress)


# =========================================================================
# 2.6. DUCK TYPING BANK CARRIER SERVICES (LỚP ĐỐI TÁC TRUNG GIAN ĐỘC LẬP)
# =========================================================================
class VietcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print("\n[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,} VND tới nhân sự {employee.employee_id}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee: BaseEmployee, amount: float):
        print(
            "\n[Hệ thống TCB Corporate]: Đang kiểm tra token bảo mật giao dịch Doanh nghiệp...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Hệ thống TCB hoàn tất lệnh chuyển tiền lương tháng: {amount:,} VND đến mã nhân viên {employee.employee_id}.")
