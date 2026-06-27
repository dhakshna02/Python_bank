"""
loan_service.py — Loan business logic with custom exceptions and logging.
"""
import logging
from decimal import Decimal

from repository.loan_repository import LoanRepository
from repository.account_repository import AccountRepository
from repository.transaction_repository import TransactionRepository
from repository.employee_repository import EmployeeRepository
from exceptions.custom_exceptions import (
    LoanAlreadyExistsException,
    InvalidLoanStatusException,
    EmployeeNotFoundException,
)

logger = logging.getLogger("maverick_bank.loan_service")


class LoanService:

    @staticmethod
    def apply(customer_id: int, loan_type: str, months: int,
              requested_amount: Decimal, collateral: dict | None = None) -> None:
        existing = LoanRepository.find_active_by_customer(customer_id)
        if existing:
            raise LoanAlreadyExistsException(status=existing["loan_status"])

        if loan_type == "PERSONAL" or collateral is None:
            LoanRepository.create_personal(loan_type, months, requested_amount, customer_id)
        else:
            LoanRepository.create_with_collateral(
                loan_type, months, requested_amount, customer_id,
                collateral["name"], collateral["address"],
                collateral["type"], collateral["value"], collateral["document"]
            )
        logger.info("Loan application created: customer_id=%d, type=%s, amount=₹%s, months=%d",
                    customer_id, loan_type, requested_amount, months)

    @staticmethod
    def get_approved_loans(customer_id: int) -> list[dict]:
        return LoanRepository.find_approved_by_customer(customer_id)

    @staticmethod
    def accept_loan(customer_id: int, loan_id: int):
        approved_amount = LoanRepository.find_approved_amount(loan_id)
        accounts = AccountRepository.find_active_by_customer(customer_id)
        if not accounts:
            raise ValueError("No active accounts found to credit loan amount.")
        return accounts, approved_amount

    @staticmethod
    def disburse_loan(loan_id: int, account_id: int,
                      approved_amount: Decimal, current_balance: Decimal) -> Decimal:
        new_balance = current_balance + approved_amount
        AccountRepository.update_balance(account_id, new_balance)
        LoanRepository.accept_by_customer(loan_id)
        TransactionRepository.create(
            "Chennai", approved_amount, new_balance,
            str(account_id), "Loan Amount Credited",
            "COMPLETED", "DEPOSIT", "CREDIT", account_id
        )
        logger.info("Loan #%d disbursed ₹%s to account #%d", loan_id, approved_amount, account_id)
        return new_balance

    @staticmethod
    def reject_loan_offer(loan_id: int) -> None:
        LoanRepository.reject_by_customer(loan_id)
        logger.info("Loan #%d offer rejected by customer", loan_id)

    # --- Employee ---

    @staticmethod
    def get_assigned_pending(employee_id: int) -> list[dict]:
        return LoanRepository.find_pending_by_employee(employee_id)

    @staticmethod
    def get_loan_details(loan_id: int) -> dict | None:
        return LoanRepository.find_loan_with_customer(loan_id)

    @staticmethod
    def get_collaterals(loan_id: int) -> list[dict]:
        return LoanRepository.find_collaterals(loan_id)

    @staticmethod
    def approve_loan(loan_id: int, approved_amount: Decimal,
                     interest_rate: Decimal) -> Decimal:
        months = LoanRepository.find_months(loan_id)
        if not months:
            raise InvalidLoanStatusException(loan_id, "months not found")
        monthly_rate = interest_rate / Decimal("12") / Decimal("100")
        if monthly_rate == 0:
            emi = approved_amount / months
        else:
            emi = (
                approved_amount
                * monthly_rate
                * ((1 + monthly_rate) ** months)
            ) / (((1 + monthly_rate) ** months) - 1)
        LoanRepository.approve(loan_id, approved_amount, interest_rate, emi)
        logger.info("Loan #%d approved: amount=₹%s, rate=%s%%, EMI=₹%.2f",
                    loan_id, approved_amount, interest_rate, emi)
        return round(emi, 2)

    @staticmethod
    def reject_loan(loan_id: int) -> None:
        LoanRepository.reject(loan_id)
        logger.info("Loan #%d rejected by employee", loan_id)

    # --- Admin ---

    @staticmethod
    def get_unassigned_pending() -> list[dict]:
        return LoanRepository.find_unassigned_pending()

    @staticmethod
    def assign_to_employee(loan_id: int, employee_id: int) -> None:
        managers = EmployeeRepository.find_managers()
        valid_ids = {m["id"] for m in managers}
        if employee_id not in valid_ids:
            raise EmployeeNotFoundException(employee_id)
        LoanRepository.assign_verifier(loan_id, employee_id)
        logger.info("Loan #%d assigned to employee #%d", loan_id, employee_id)
