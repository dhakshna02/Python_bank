"""
custom_exceptions.py — All custom exceptions for Mavericks Bank.
"""


class InsufficientBalanceException(Exception):
    def __init__(self, available: float = None, requested: float = None):
        if available is not None and requested is not None:
            msg = f"Insufficient balance. Available: ₹{available:.2f}, Requested: ₹{requested:.2f}"
        else:
            msg = "Insufficient balance for this transaction."
        super().__init__(msg)


class UnauthorizedAccessException(Exception):
    def __init__(self, action: str = None):
        msg = f"Unauthorized: you do not have permission to perform '{action}'." if action else \
              "Unauthorized access. Please login first."
        super().__init__(msg)


class TokenExpiredException(Exception):
    def __init__(self):
        super().__init__("Session token has expired. Please login again.")


class InvalidTokenException(Exception):
    def __init__(self):
        super().__init__("Invalid or tampered session token. Please login again.")


class UserNotFoundException(Exception):
    def __init__(self, username: str = None):
        msg = f"User '{username}' not found." if username else "User not found."
        super().__init__(msg)


class DuplicateUserException(Exception):
    def __init__(self, username: str = None):
        msg = f"Username '{username}' is already taken. Choose a different one." if username else \
              "Username already exists."
        super().__init__(msg)


class LoanAlreadyExistsException(Exception):
    def __init__(self, status: str = None):
        msg = f"You already have an active loan with status '{status}'. Resolve it before applying again." \
              if status else "An active loan already exists for this customer."
        super().__init__(msg)


class InvalidLoanStatusException(Exception):
    def __init__(self, loan_id: int = None, current_status: str = None):
        msg = f"Loan #{loan_id} cannot be processed in its current status: '{current_status}'." \
              if loan_id and current_status else "Invalid loan status for this operation."
        super().__init__(msg)


class EmployeeNotFoundException(Exception):
    def __init__(self, employee_id: int = None):
        msg = f"Employee with ID {employee_id} not found." if employee_id else "Employee not found."
        super().__init__(msg)


class BeneficiaryNotFoundException(Exception):
    def __init__(self, account_number: int = None):
        msg = f"Beneficiary with account number {account_number} not found." \
              if account_number else "Beneficiary not found."
        super().__init__(msg)


class InvalidAccountStatusException(Exception):
    def __init__(self, account_id: int = None, status: str = None):
        msg = f"Account #{account_id} is currently '{status}' and cannot be used for this operation." \
              if account_id and status else "Account is not in a valid state for this operation."
        super().__init__(msg)


class SessionExpiredException(Exception):
    def __init__(self):
        super().__init__("Your session has expired. Please login again to continue.")

class InvalidCredentialsException(Exception):
    def __init__(self):
        super().__init__("Invalid username or password.")