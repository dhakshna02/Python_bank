from enum import Enum

class RemarkRole(Enum):
    ADMIN = "ADMIN"
    CUSTOMER = "CUSTOMER"
    EMPLOYEE = "EMPLOYEE"


class RemarkStatus(Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"