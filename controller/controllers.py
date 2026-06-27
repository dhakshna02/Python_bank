"""
controllers.py — All controllers for Mavericks Bank.

JWT token is held in jwt_utils._active_token (in-memory session).
Each controller that needs auth calls require_role() before acting.
"""
import logging

from service.auth_service import AuthService
from service.account_service import AccountService
from service.beneficiary_service import BeneficiaryService
from service.loan_service import LoanService
from service.employee_service import EmployeeService
from repository.account_repository import AccountRepository
from repository.employee_repository import EmployeeRepository
from view.auth_view import AuthView
from view.account_view import AccountView
from view.loan_beneficiary_employee_view import (
    BeneficiaryView, LoanView, EmployeeAdminView
)

from exceptions.AccountNotFoundExcep import AccountNotFoundException
from exceptions.InvalidAmountException import InvalidAmountException
from exceptions.custom_exceptions import (
    InsufficientBalanceException,
    UnauthorizedAccessException,
    TokenExpiredException,
    InvalidTokenException,
    UserNotFoundException,
    DuplicateUserException,
    LoanAlreadyExistsException,
    InvalidLoanStatusException,
    EmployeeNotFoundException,
    BeneficiaryNotFoundException,
    InvalidAccountStatusException,
    SessionExpiredException,
    InvalidCredentialsException
)
from util.jwt_utils import get_active_token, require_role

logger = logging.getLogger("maverick_bank.controllers")


def _guard(role: str) -> dict:
    """Helper: validate active JWT token and check role. Raises on failure."""
    token = get_active_token()
    if token is None:
        raise SessionExpiredException()
    return require_role(token, role, "ADMIN")  # ADMIN can do anything


# ─────────────────────────────────────────────────────────────────────
# Auth Controller
# ─────────────────────────────────────────────────────────────────────

class AuthController:

    @staticmethod
    def login() -> dict | None:
        
        # get the input of username and password for the login 
        username, password = AuthView.get_login_credentials()
        try:
            user = AuthService.login(username, password)
            if user:
                AuthView.show_login_success(user["username"], user["role"])
                logger.info("AuthController: user '%s' logged in successfully", username)
            else:
                AuthView.show_login_failed("Invalid username or password.")
                logger.warning("AuthController: login failed for '%s' (bad password)", username)
            return user
      
        except (TokenExpiredException, InvalidTokenException) as e:
            AuthView.show_error(str(e))
            return None
        except InvalidCredentialsException :
            print("Invalid Credientials")





    @staticmethod
    def signup() -> None:
        data = AuthView.get_signup_data()
        try:
            user_id = AuthService.signup_customer(**data)
            AuthView.show_signup_success(user_id)
        except DuplicateUserException as e:
            AuthView.show_error(str(e))
            logger.warning("AuthController signup: %s", str(e))
        except Exception as e:
            AuthView.show_error(str(e))
            logger.error("AuthController signup error: %s", str(e))


# ─────────────────────────────────────────────────────────────────────
# Account Controller
# ─────────────────────────────────────────────────────────────────────

class AccountController:

    @staticmethod
    def open_account(customer_id: int) -> None:
        try:
            _guard("CUSTOMER")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        account_type = AccountView.get_account_type()
        try:
            account_id = AccountService.open_account(customer_id, account_type)
            AccountView.show_account_created(account_id)
            logger.info("Account #%d opened for customer_id=%d", account_id, customer_id)
        except Exception as e:
            print(f"Account Creation Failed: {e}")
            logger.error("open_account failed for customer_id=%d: %s", customer_id, str(e))

    @staticmethod
    def view_accounts(customer_id: int) -> None:
        accounts = AccountService.get_all_accounts(customer_id)
        AccountView.show_accounts(accounts)
        logger.debug("Viewed %d accounts for customer_id=%d", len(accounts), customer_id)

    @staticmethod
    def deposit(customer_id: int) -> None:
        try:
            _guard("CUSTOMER")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        accounts = AccountService.get_active_accounts(customer_id)
        if not accounts:
            print("No active accounts found.")
            return
        AccountView.show_active_accounts(accounts)
        account_id, amount = AccountView.get_account_and_amount("Deposit")
        try:
            new_balance = AccountService.deposit(customer_id, account_id, amount)
            AccountView.show_deposit_success(amount, new_balance)
            logger.info("Deposit ₹%s to account #%d | new_balance=₹%s", amount, account_id, new_balance)
        except (AccountNotFoundException, InvalidAmountException,
                InsufficientBalanceException, ValueError) as e:
            print(str(e))
            logger.warning("Deposit failed for customer_id=%d: %s", customer_id, str(e))
        except Exception as e:
            print(f"Error: {e}")
            logger.error("Deposit error for customer_id=%d: %s", customer_id, str(e))

    @staticmethod
    def withdraw(customer_id: int) -> None:
        try:
            _guard("CUSTOMER")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        accounts = AccountService.get_active_accounts(customer_id)
        if not accounts:
            print("No active accounts found.")
            return
        AccountView.show_active_accounts(accounts)
        account_id, amount = AccountView.get_account_and_amount("Withdraw")
        try:
            new_balance = AccountService.withdraw(customer_id, account_id, amount)
            AccountView.show_withdraw_success(amount, new_balance)
            logger.info("Withdrawal ₹%s from account #%d | new_balance=₹%s", amount, account_id, new_balance)
        except (AccountNotFoundException, InvalidAmountException,
                InsufficientBalanceException, ValueError) as e:
            print(str(e))
            logger.warning("Withdrawal failed for customer_id=%d: %s", customer_id, str(e))
        except Exception as e:
            print(f"Error: {e}")
            logger.error("Withdrawal error: %s", str(e))

    @staticmethod
    def transfer(customer_id: int) -> None:
        try:
            _guard("CUSTOMER")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        print("\n===== TRANSFER MONEY =====")
        print("1. Within Bank")
        print("2. Outside Bank")
        choice = input("Enter Choice : ")

        if choice == "1":
            accounts = AccountService.get_active_accounts(customer_id)
            beneficiaries = BeneficiaryService.get_internal(customer_id)
            result = AccountView.get_transfer_input_within(accounts, beneficiaries)
            if result is None:
                return
            src_id, dest_acc, amount, remarks = result
            try:
                balance = AccountService.transfer_within_bank(
                    customer_id, src_id, dest_acc, amount, remarks)
                AccountView.show_transfer_success(amount, balance)
                logger.info("Within-bank transfer ₹%s from acc#%d to acc#%d", amount, src_id, dest_acc)
            except (AccountNotFoundException, InvalidAmountException, InsufficientBalanceException) as e:
                print(f"Transfer Failed: {e}")
                logger.warning("Within-bank transfer failed: %s", str(e))
            except Exception as e:
                print(f"Error: {e}")
                logger.error("Within-bank transfer error: %s", str(e))

        elif choice == "2":
            accounts = AccountService.get_active_accounts(customer_id)
            beneficiaries = BeneficiaryService.get_external(customer_id)
            result = AccountView.get_transfer_input_outside(accounts, beneficiaries)
            if result is None:
                return
            src_id, dest_acc, dest_ifsc, amount, remarks = result
            try:
                balance = AccountService.transfer_outside_bank(
                    customer_id, src_id, dest_acc, dest_ifsc, amount, remarks)
                AccountView.show_transfer_success(amount, balance)
                logger.info("Outside-bank transfer ₹%s from acc#%d to %s/%s", amount, src_id, dest_acc, dest_ifsc)
            except (AccountNotFoundException, InvalidAmountException, InsufficientBalanceException) as e:
                print(f"Transfer Failed: {e}")
                logger.warning("Outside-bank transfer failed: %s", str(e))
            except Exception as e:
                print(f"Error: {e}")
                logger.error("Outside-bank transfer error: %s", str(e))
        else:
            print("Invalid Choice")

    @staticmethod
    def view_transactions(customer_id: int) -> None:
        transactions = AccountService.get_transactions(customer_id)
        AccountView.show_transactions(transactions)
        logger.debug("Viewed %d transactions for customer_id=%d", len(transactions), customer_id)

    # --- Admin ---

    @staticmethod
    def allocate_account_to_employee() -> None:
        try:
            _guard("ADMIN")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        accounts = AccountService.get_pending_unassigned_accounts()
        AccountView.show_pending_unassigned(accounts)
        if not accounts:
            return
        managers = EmployeeRepository.find_managers()
        if not managers:
            raise EmployeeNotFoundException()
        account_id, manager_id = AccountView.get_allocation_input(managers)
        try:
            AccountService.assign_account_to_employee(account_id, manager_id)
            print("\nAccount Allocated Successfully")
            logger.info("Account #%d allocated to employee #%d", account_id, manager_id)
        except EmployeeNotFoundException as e:
            print(f"Allocation Failed: {e}")
            logger.warning("allocate_account: %s", str(e))
        except Exception as e:
            print(f"Allocation Failed: {e}")
            logger.error("allocate_account error: %s", str(e))

    # --- Employee ---

    @staticmethod
    def approve_reject_account(employee_id: int) -> None:
        try:
            _guard("EMPLOYEE")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        accounts = AccountService.get_assigned_pending_accounts(employee_id)
        AccountView.show_assigned_pending(accounts)
        if not accounts:
            return
        choice, account_id = AccountView.get_approve_reject_choice(account_id=None)
        details = AccountService.get_account_full_details(account_id, employee_id)
        if not details:
            raise InvalidAccountStatusException(account_id, "NOT_FOUND")
        AccountView.show_account_full_details(details)
        try:
            if choice == "1":
                AccountService.approve_account(account_id)
                print("\nAccount Approved Successfully")
                logger.info("Employee #%d approved account #%d", employee_id, account_id)
            elif choice == "2":
                AccountService.reject_account(account_id)
                print("\nAccount Rejected")
                logger.info("Employee #%d rejected account #%d", employee_id, account_id)
            else:
                print("Invalid Choice")
        except InvalidAccountStatusException as e:
            print(f"Error: {e}")
            logger.warning("approve_reject_account: %s", str(e))
        except Exception as e:
            print(f"Error: {e}")
            logger.error("approve_reject_account error: %s", str(e))


# ─────────────────────────────────────────────────────────────────────
# Beneficiary Controller
# ─────────────────────────────────────────────────────────────────────

class BeneficiaryController:

    @staticmethod
    def add(customer_id: int) -> None:
        try:
            _guard("CUSTOMER")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        kind, account_number, ifsc, payee_name = BeneficiaryView.get_add_input()
        try:
            if kind == "internal":
                BeneficiaryService.add_internal(customer_id, account_number)
            elif kind == "external":
                BeneficiaryService.add_external(customer_id, account_number, ifsc, payee_name)
            else:
                print("Invalid Choice")
                return
            BeneficiaryView.show_success("Beneficiary Added Successfully")
            logger.info("Beneficiary account#%s added for customer_id=%d", account_number, customer_id)
        except (AccountNotFoundException, BeneficiaryNotFoundException) as e:
            BeneficiaryView.show_error(str(e))
            logger.warning("add_beneficiary failed: %s", str(e))
        except Exception as e:
            BeneficiaryView.show_error(str(e))
            logger.error("add_beneficiary error: %s", str(e))

    @staticmethod
    def view_all(customer_id: int) -> None:
        beneficiaries = BeneficiaryService.get_all(customer_id)
        BeneficiaryView.show_beneficiaries(beneficiaries)


# ─────────────────────────────────────────────────────────────────────
# Loan Controller
# ─────────────────────────────────────────────────────────────────────

class LoanController:

    @staticmethod
    def apply(customer_id: int) -> None:
        try:
            _guard("CUSTOMER")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        print("\n===== APPLY LOAN =====")
        loan_type = LoanView.get_loan_type()
        if loan_type is None:
            return
        requested_amount, months = LoanView.get_amount_and_months()
        collateral = None
        if loan_type != "PERSONAL":
            collateral = LoanView.get_collateral_input()
        try:
            LoanService.apply(customer_id, loan_type, months, requested_amount, collateral)
            LoanView.show_loan_applied()
            logger.info("Loan application submitted: customer_id=%d, type=%s, amount=%s",
                        customer_id, loan_type, requested_amount)
        except LoanAlreadyExistsException as e:
            print(str(e))
            logger.warning("Loan apply blocked: %s", str(e))
        except ValueError as e:
            print(str(e))
            logger.warning("Loan apply ValueError: %s", str(e))
        except Exception as e:
            print(f"Error: {e}")
            logger.error("Loan apply error: %s", str(e))

    @staticmethod
    def view_loans(customer_id: int) -> None:
        loans = LoanService.get_approved_loans(customer_id)
        LoanView.show_approved_loans(loans)
        if not loans:
            return
        result = LoanView.get_loan_decision(loans)
        if result is None:
            return
        loan_id, choice = result

        if choice == "1":
            accounts, approved_amount = LoanService.accept_loan(customer_id, loan_id)
            if not accounts:
                return
            AccountView.show_active_accounts(accounts)
            while True:
                try:
                    acc_id = int(input("\nEnter Account ID : "))
                    selected = next((a for a in accounts if a["id"] == acc_id), None)
                    if selected:
                        break
                    print("Invalid Account ID")
                except Exception:
                    print("Enter Valid Account ID")
            new_balance = LoanService.disburse_loan(loan_id, acc_id, approved_amount, selected["balance"])
            LoanView.show_loan_accepted(approved_amount, new_balance)
            logger.info("Loan #%d disbursed ₹%s to account #%d", loan_id, approved_amount, acc_id)

        elif choice == "2":
            if LoanView.confirm_rejection("loan offer"):
                LoanService.reject_loan_offer(loan_id)
                print("\nLoan Offer Rejected Successfully")
                logger.info("Loan #%d offer rejected by customer_id=%d", loan_id, customer_id)
            else:
                print("\nLoan Rejection Cancelled")
        elif choice == "0":
            return
        else:
            print("Invalid Choice")

    # --- Employee ---

    @staticmethod
    def approve_reject_loan(employee_id: int) -> None:
        try:
            _guard("EMPLOYEE")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        loans = LoanService.get_assigned_pending(employee_id)
        LoanView.show_pending_loans(loans)
        if not loans:
            return
        result = LoanView.get_approval_input(loans)
        if result is None:
            return
        loan_id, choice = result

        details = LoanService.get_loan_details(loan_id)
        if details:
            LoanView.show_loan_details(details)

        collaterals = LoanService.get_collaterals(loan_id)
        LoanView.show_collaterals(collaterals)

        if choice == "1":
            approved_amount, interest_rate = LoanView.get_approve_details()
            try:
                from repository.loan_repository import LoanRepository
                months = LoanRepository.find_months(loan_id)
                emi = LoanService.approve_loan(loan_id, approved_amount, interest_rate)
                LoanView.show_loan_approved(approved_amount, interest_rate, months, emi)
                logger.info("Employee #%d approved loan #%d: amount=₹%s, rate=%s%%",
                            employee_id, loan_id, approved_amount, interest_rate)
            except InvalidLoanStatusException as e:
                print(f"Error: {e}")
                logger.warning("approve_loan: %s", str(e))
            except Exception as e:
                print(f"Error: {e}")
                logger.error("approve_loan error: %s", str(e))

        elif choice == "2":
            if LoanView.confirm_rejection():
                try:
                    LoanService.reject_loan(loan_id)
                    print("\nLoan Rejected Successfully")
                    logger.info("Employee #%d rejected loan #%d", employee_id, loan_id)
                except Exception as e:
                    print(f"Error: {e}")
                    logger.error("reject_loan error: %s", str(e))
            else:
                print("\nLoan Rejection Cancelled")
        elif choice == "0":
            return
        else:
            print("Invalid Choice")

    # --- Admin ---

    @staticmethod
    def allocate_loan(employee_id: int = None) -> None:
        try:
            _guard("ADMIN")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        loans = LoanService.get_unassigned_pending()
        LoanView.show_pending_unassigned_loans(loans)
        if not loans:
            return
        managers = EmployeeRepository.find_managers()
        if not managers:
            raise EmployeeNotFoundException()
        loan_id, manager_id = LoanView.get_loan_allocation_input(managers)
        try:
            LoanService.assign_to_employee(loan_id, manager_id)
            print("\nLoan Allocated Successfully")
            logger.info("Loan #%d allocated to employee #%d", loan_id, manager_id)
        except EmployeeNotFoundException as e:
            print(f"Allocation Failed: {e}")
            logger.warning("allocate_loan: %s", str(e))
        except Exception as e:
            print(f"Loan Allocation Failed: {e}")
            logger.error("allocate_loan error: %s", str(e))


# ─────────────────────────────────────────────────────────────────────
# Employee / Admin Controller
# ─────────────────────────────────────────────────────────────────────

class EmployeeAdminController:

    @staticmethod
    def create_employee() -> None:
        try:
            _guard("ADMIN")
        except (SessionExpiredException, TokenExpiredException,
                InvalidTokenException, UnauthorizedAccessException) as e:
            print(f"\n[Auth] {e}")
            return

        data = EmployeeAdminView.get_create_employee_input()
        try:
            user_id = EmployeeService.create_employee(**data)
            EmployeeAdminView.show_employee_created(user_id)
            logger.info("Employee created: user_id=%d, username='%s'", user_id, data.get("username"))
        except DuplicateUserException as e:
            EmployeeAdminView.show_error(str(e))
            logger.warning("create_employee: %s", str(e))
        except Exception as e:
            EmployeeAdminView.show_error(str(e))
            logger.error("create_employee error: %s", str(e))
