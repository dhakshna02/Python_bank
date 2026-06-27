"""
account_service.py — Account business logic with custom exceptions and logging.
"""
import logging
from decimal import Decimal

from repository.account_repository import AccountRepository
from repository.transaction_repository import TransactionRepository
from exceptions.AccountNotFoundExcep import AccountNotFoundException
from exceptions.InvalidAmountException import InvalidAmountException
from exceptions.custom_exceptions import (
    InsufficientBalanceException,
    InvalidAccountStatusException,
    EmployeeNotFoundException,
)

logger = logging.getLogger("maverick_bank.account_service")


class AccountService:

    @staticmethod
    def open_account(customer_id: int, account_type: str) -> int:
        account_id = AccountRepository.create(account_type, customer_id)
        logger.info("Account #%d created (type=%s) for customer_id=%d",
                    account_id, account_type, customer_id)
        return account_id

    @staticmethod
    def get_active_accounts(customer_id: int) -> list[dict]:
        return AccountRepository.find_active_by_customer(customer_id)

    @staticmethod
    def get_all_accounts(customer_id: int) -> list[dict]:
        return AccountRepository.find_all_by_customer(customer_id)

    @staticmethod
    def deposit(customer_id: int, account_id: int, amount: Decimal) -> Decimal:
        if amount <= 0:
            raise InvalidAmountException()
        accounts = AccountRepository.find_active_by_customer(customer_id)
        if not accounts:
            raise AccountNotFoundException()
        selected = next((a for a in accounts if a["id"] == account_id), None)
        if selected is None:
            raise AccountNotFoundException()

        new_balance = selected["balance"] + amount
        AccountRepository.update_balance(account_id, new_balance)
        TransactionRepository.create(
            "Chennai", amount, new_balance,
            str(account_id), "Cash Deposit",
            "COMPLETED", "DEPOSIT", "CREDIT", account_id
        )
        logger.info("Deposit ₹%s to account #%d | balance: ₹%s → ₹%s",
                    amount, account_id, selected["balance"], new_balance)
        return new_balance

    @staticmethod
    def withdraw(customer_id: int, account_id: int, amount: Decimal) -> Decimal:
        if amount <= 0:
            raise InvalidAmountException()
        accounts = AccountRepository.find_active_by_customer(customer_id)
        if not accounts:
            raise AccountNotFoundException()
        selected = next((a for a in accounts if a["id"] == account_id), None)
        if selected is None:
            raise AccountNotFoundException()
        if amount > selected["balance"]:
            raise InsufficientBalanceException(
                available=float(selected["balance"]),
                requested=float(amount)
            )

        new_balance = selected["balance"] - amount
        AccountRepository.update_balance(account_id, new_balance)
        TransactionRepository.create(
            "Chennai", amount, new_balance,
            str(account_id), "Cash Withdrawal",
            "COMPLETED", "WITHDRAW", "DEBIT", account_id
        )
        logger.info("Withdrawal ₹%s from account #%d | balance: ₹%s → ₹%s",
                    amount, account_id, selected["balance"], new_balance)
        return new_balance

    @staticmethod
    def transfer_within_bank(customer_id: int, source_account_id: int,
                              dest_account_number: int,
                              amount: Decimal, remarks: str) -> Decimal:
        accounts = AccountRepository.find_active_by_customer(customer_id)
        source = next((a for a in accounts if a["id"] == source_account_id), None)
        if source is None:
            raise AccountNotFoundException()
        if amount <= 0:
            raise InvalidAmountException()
        if amount > source["balance"]:
            raise InsufficientBalanceException(
                available=float(source["balance"]),
                requested=float(amount)
            )

        destination = AccountRepository.find_by_id(dest_account_number)
        if destination is None:
            raise AccountNotFoundException()

        source_balance = source["balance"] - amount
        dest_balance = destination["balance"] + amount

        AccountRepository.update_balance(source_account_id, source_balance)
        AccountRepository.update_balance(dest_account_number, dest_balance)

        TransactionRepository.create(
            "Chennai", amount, source_balance,
            str(dest_account_number), remarks,
            "COMPLETED", "BANK_TRANSFER", "DEBIT", source_account_id
        )
        TransactionRepository.create(
            "Chennai", amount, dest_balance,
            str(dest_account_number), remarks,
            "COMPLETED", "BANK_TRANSFER", "CREDIT", dest_account_number
        )
        logger.info("Within-bank transfer ₹%s: acc#%d → acc#%d",
                    amount, source_account_id, dest_account_number)
        return source_balance

    @staticmethod
    def transfer_outside_bank(customer_id: int, source_account_id: int,
                               dest_account_number: int, dest_ifsc: str,
                               amount: Decimal, remarks: str) -> Decimal:
        accounts = AccountRepository.find_active_by_customer(customer_id)
        source = next((a for a in accounts if a["id"] == source_account_id), None)
        if source is None:
            raise AccountNotFoundException()
        if amount <= 0:
            raise InvalidAmountException()
        if amount > source["balance"]:
            raise InsufficientBalanceException(
                available=float(source["balance"]),
                requested=float(amount)
            )

        new_balance = source["balance"] - amount
        AccountRepository.update_balance(source_account_id, new_balance)
        TransactionRepository.create(
            dest_ifsc, amount, new_balance,
            str(dest_account_number), remarks,
            "COMPLETED", "BANK_TRANSFER", "DEBIT", source_account_id
        )
        logger.info("Outside-bank transfer ₹%s: acc#%d → %s/%s",
                    amount, source_account_id, dest_account_number, dest_ifsc)
        return new_balance

    @staticmethod
    def get_transactions(customer_id: int) -> list[dict]:
        return TransactionRepository.find_by_customer(customer_id)

    # --- Admin / Employee ---

    @staticmethod
    def get_pending_unassigned_accounts() -> list[dict]:
        return AccountRepository.find_pending_unassigned()

    @staticmethod
    def assign_account_to_employee(account_id: int, employee_id: int) -> None:
        AccountRepository.assign_employee(account_id, employee_id)
        logger.info("Account #%d assigned to employee #%d", account_id, employee_id)

    @staticmethod
    def get_assigned_pending_accounts(employee_id: int) -> list[dict]:
        return AccountRepository.find_pending_by_employee(employee_id)

    @staticmethod
    def get_account_full_details(account_id: int, employee_id: int) -> dict | None:
        return AccountRepository.find_full_details(account_id, employee_id)

    @staticmethod
    def approve_account(account_id: int) -> None:
        AccountRepository.approve(account_id)
        logger.info("Account #%d approved", account_id)

    @staticmethod
    def reject_account(account_id: int) -> None:
        AccountRepository.reject(account_id)
        logger.info("Account #%d rejected", account_id)
