"""
main.py — Mavericks Bank entry point.

Flow:
  main() → shows main menu → delegates to AuthController
  After login, role-specific menu delegates to the appropriate Controller.
"""
import sys
import os
import logging

from util.jwt_utils import get_active_token, validate_token
from exceptions.custom_exceptions import TokenExpiredException

# ── Bootstrap path so imports work when run directly ─────────────────
sys.path.insert(0, os.path.dirname(__file__))

# ── Set up logging before anything else ──────────────────────────────
from util.logger_config import setup_logging
setup_logging()

logger = logging.getLogger("maverick_bank.main")

from view.auth_view import AuthView
from controller.controllers import (
    AuthController,
    AccountController,
    BeneficiaryController,
    LoanController,
    EmployeeAdminController,
)
from service.auth_service import AuthService


def customer_menu(user: dict) -> None:
    customer_id = AuthService.get_customer_id(user["id"])
    logger.info("Customer menu entered: user_id=%d, customer_id=%d", user["id"], customer_id)

    while True:
        print("\n===== CUSTOMER MENU =====")
        print("1.  Open Account")
        print("2.  View all Accounts")
        print("3.  View all Transactions")
        print("4.  Withdraw")
        print("5.  Deposit")
        print("6.  Transfer")
        print("7.  Add Beneficiary")
        print("8.  View all Beneficiaries")
        print("9.  Apply Loan")
        print("10. View Loans")
        print("0.  Logout")

        choice = input("Enter Choice : ")
        
        try:
            validate_token(get_active_token())
        except TokenExpiredException:
            print("\nSession expired! Please login again.")
            AuthService.logout()
            break 

        if choice == "1":
            AccountController.open_account(customer_id)
        elif choice == "2":
            AccountController.view_accounts(customer_id)
        elif choice == "3":
            AccountController.view_transactions(customer_id)
        elif choice == "4":
            AccountController.withdraw(customer_id)
        elif choice == "5":
            AccountController.deposit(customer_id)
        elif choice == "6":
            AccountController.transfer(customer_id)
        elif choice == "7":
            BeneficiaryController.add(customer_id)
        elif choice == "8":
            BeneficiaryController.view_all(customer_id)
        elif choice == "9":
            LoanController.apply(customer_id)
        elif choice == "10":
            LoanController.view_loans(customer_id)
        elif choice == "0":
            AuthService.logout()
            print("Logged out successfully!")
            logger.info("Customer user_id=%d logged out", user["id"])
            break
        else:
            print("Invalid Choice")


def employee_menu(user: dict) -> None:
    employee_id = AuthService.get_employee_id(user["id"])
    logger.info("Employee menu entered: user_id=%d, employee_id=%d", user["id"], employee_id)

    while True:
        print("\n===== EMPLOYEE MENU =====")
        print("1. View / Approve Assigned Accounts")
        print("2. View / Approve Assigned Loans")
        print("3. Logout")

        choice = input("Enter Choice : ")
        try:
            validate_token(get_active_token())
        except TokenExpiredException:
            print("\nSession expired! Please login again.")
            AuthService.logout()
            break 

        if choice == "1":
            AccountController.approve_reject_account(employee_id)
        elif choice == "2":
            LoanController.approve_reject_loan(employee_id)
        elif choice == "3":
            AuthService.logout()
            print("Logged Out Successfully")
            logger.info("Employee user_id=%d logged out", user["id"])
            break
        else:
            print("Invalid Choice")


def admin_menu(user: dict) -> None:
    logger.info("Admin menu entered: user_id=%d", user["id"])

    while True:
        print("\n===== ADMIN MENU =====")
        print("1. Create Employee")
        print("2. Allocate Account to Employee")
        print("3. Allocate Loan to Employee")
        print("4. Logout")

        choice = input("Enter Choice : ")
        try:
            validate_token(get_active_token())
        except TokenExpiredException:
            print("\nSession expired! Please login again.")
            AuthService.logout()
            break 

        if choice == "1":
            EmployeeAdminController.create_employee()
        elif choice == "2":
            AccountController.allocate_account_to_employee()
        elif choice == "3":
            LoanController.allocate_loan()
        elif choice == "4":
            AuthService.logout()
            print("Logged Out Successfully")
            logger.info("Admin user_id=%d logged out", user["id"])
            break
        else:
            print("Invalid Choice")

# this the opening page 

def main() -> None:
    logger.info("Application started")
    while True:
        choice = AuthView.show_main_menu()

        if choice == "1":
            user = AuthController.login()
            if user:
                role = user["role"]
                if role == "CUSTOMER":
                    customer_menu(user)
                elif role == "EMPLOYEE":
                    employee_menu(user)
                elif role == "ADMIN":
                    admin_menu(user)

        elif choice == "2":
            AuthController.signup()

        elif choice == "3":
            AuthView.show_goodbye()
            logger.info("Application exited by user")
            break

        else:
            print("\nInvalid Choice")


if __name__ == "__main__":
    main()
