from repository.employee_repository import EmployeeRepository
from repository.user_repository import UserRepository


class EmployeeService:

    @staticmethod
    def create_employee(name: str, mob_no: str, email: str,
                        designation: str, username: str, password: str) -> int:
        user_id = UserRepository.create(password, "EMPLOYEE", username)
        EmployeeRepository.create(designation, email, mob_no, name, user_id)
        return user_id

    @staticmethod
    def get_managers() -> list[dict]:
        return EmployeeRepository.find_managers()
