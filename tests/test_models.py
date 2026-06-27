"""
Basic pytest tests for Maverick Bank MVC models.
Covers: Account, Customer, Loan, Transaction, User, Employee, Beneficiary, AgeValidator
"""

import pytest
from datetime import date, datetime

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from maverick_bank_mvc.model.account import Account
from maverick_bank_mvc.model.customer import Customer
from maverick_bank_mvc.model.loan import Loan
from maverick_bank_mvc.model.transaction import Transaction
from maverick_bank_mvc.model.user import User
from maverick_bank_mvc.model.employee import Employee
from maverick_bank_mvc.model.beneficiary import Beneficiary
from maverick_bank_mvc.util.ageCalculator import AgeValidator


# ─────────────────────────────────────────────
# Fixtures
# ─────────────────────────────────────────────

@pytest.fixture
def sample_account():
    return Account(
        account_id="ACC001",
        customer_id="CUST001",
        balance=5000.0,
        account_status="ACTIVE",
        account_type="SAVINGS",
        account_branch="Chennai",
        ifsc="MAVK0001234"
    )


@pytest.fixture
def sample_customer():
    return Customer(
        customer_id="CUST001",
        date_of_birth=date(1995, 6, 15),
        address="12, MG Road, Chennai",
        address_proof="Aadhaar",
        annual_income=600000,
        gender="Male",
        identity_proof="PAN",
        income_certificate="Form16",
        mail_id="ravi@example.com",
        mobile_no="9876543210",
        name="Ravi Kumar",
        occupation="Engineer",
        pan_no="ABCDE1234F",
        photograph="photo.jpg",
        signature="sign.png",
        user_id="USR001"
    )


@pytest.fixture
def sample_loan():
    return Loan(
        loan_id="LOAN001",
        loan_balance=200000.0,
        approved_at=date(2024, 1, 10),
        approved_loan_amount=200000.0,
        asset_verifier_id="EMP002",
        collateral_status="VERIFIED",
        customer_loan_decision="ACCEPTED",
        emi=5000.0,
        financial_analyst_id="EMP003",
        interest_rate=8.5,
        loan_status="ACTIVE",
        loan_type="HOME",
        months=48,
        requested_loan_amount=250000.0,
        risk_rating="LOW",
        customer_id="CUST001",
        loan_verifier="EMP001"
    )


@pytest.fixture
def sample_transaction():
    return Transaction(
        transaction_id="TXN001",
        ifsc="MAVK0001234",
        amount=1000.0,
        balance_after_transaction=4000.0,
        created_at=datetime(2024, 6, 1, 10, 30),
        destination_account="ACC002",
        remarks="Monthly rent",
        transaction_status="SUCCESS",
        transaction_type="TRANSFER",
        transaction_flow="DEBIT",
        source_account="ACC001"
    )


@pytest.fixture
def sample_user():
    return User(
        user_id="USR001",
        created_at=datetime(2023, 1, 1),
        updated_at=datetime(2024, 1, 1),
        password="hashed_pass_123",
        role="CUSTOMER",
        user_name="ravi_kumar"
    )


@pytest.fixture
def sample_employee():
    return Employee(
        employee_id="EMP001",
        designation="MANAGER",
        email="manager@maverickbank.com",
        mob_no="9000000001",
        name="Anita Sharma",
        user_id="USR010"
    )


@pytest.fixture
def sample_beneficiary():
    return Beneficiary(
        beneficiary_id="BEN001",
        ifsc="SBIN0001234",
        account_number="1234567890",
        payee_name="Priya Nair",
        customer_id="CUST001"
    )


# ─────────────────────────────────────────────
# Account Tests
# ─────────────────────────────────────────────

def test_account_id(sample_account):
    assert sample_account.account_id == "ACC001"

def test_account_customer_id(sample_account):
    assert sample_account.customer_id == "CUST001"

def test_account_balance_initial(sample_account):
    assert sample_account.balance == 5000.0

def test_account_balance_setter(sample_account):
    sample_account.balance = 8000.0
    assert sample_account.balance == 8000.0

def test_account_status(sample_account):
    assert sample_account.account_status == "ACTIVE"

def test_account_type(sample_account):
    assert sample_account.account_type == "SAVINGS"

def test_account_ifsc(sample_account):
    assert sample_account.ifsc == "MAVK0001234"

def test_account_branch(sample_account):
    assert sample_account.account_branch == "Chennai"


# ─────────────────────────────────────────────
# Customer Tests
# ─────────────────────────────────────────────

def test_customer_id(sample_customer):
    assert sample_customer.customer_id == "CUST001"

def test_customer_name(sample_customer):
    assert sample_customer.name == "Ravi Kumar"

def test_customer_email(sample_customer):
    assert sample_customer.mail_id == "ravi@example.com"

def test_customer_pan(sample_customer):
    assert sample_customer.pan_no == "ABCDE1234F"

def test_customer_mobile(sample_customer):
    assert sample_customer.mobile_no == "9876543210"

def test_customer_annual_income(sample_customer):
    assert sample_customer.annual_income == 600000

def test_customer_gender(sample_customer):
    assert sample_customer.gender == "Male"

def test_customer_name_setter(sample_customer):
    sample_customer.name = "Ravi K"
    assert sample_customer.name == "Ravi K"


# ─────────────────────────────────────────────
# Loan Tests
# ─────────────────────────────────────────────

def test_loan_id(sample_loan):
    assert sample_loan.loan_id == "LOAN001"

def test_loan_balance(sample_loan):
    assert sample_loan.loan_balance == 200000.0

def test_loan_emi(sample_loan):
    assert sample_loan.emi == 5000.0

def test_loan_interest_rate(sample_loan):
    assert sample_loan.interest_rate == 8.5

def test_loan_months(sample_loan):
    assert sample_loan.months == 48

def test_loan_type(sample_loan):
    assert sample_loan.loan_type == "HOME"

def test_loan_status(sample_loan):
    assert sample_loan.loan_status == "ACTIVE"

def test_loan_requested_amount(sample_loan):
    assert sample_loan.requested_loan_amount == 250000.0

def test_loan_balance_setter(sample_loan):
    sample_loan.loan_balance = 195000.0
    assert sample_loan.loan_balance == 195000.0


# ─────────────────────────────────────────────
# Transaction Tests
# ─────────────────────────────────────────────

def test_transaction_id(sample_transaction):
    assert sample_transaction.transaction_id == "TXN001"

def test_transaction_amount(sample_transaction):
    assert sample_transaction.amount == 1000.0

def test_transaction_balance_after(sample_transaction):
    assert sample_transaction.balance_after_transaction == 4000.0

def test_transaction_type(sample_transaction):
    assert sample_transaction.transaction_type == "TRANSFER"

def test_transaction_flow(sample_transaction):
    assert sample_transaction.transaction_flow == "DEBIT"

def test_transaction_status(sample_transaction):
    assert sample_transaction.transaction_status == "SUCCESS"

def test_transaction_source_account(sample_transaction):
    assert sample_transaction.source_account == "ACC001"

def test_transaction_destination_account(sample_transaction):
    assert sample_transaction.destination_account == "ACC002"


# ─────────────────────────────────────────────
# User Tests
# ─────────────────────────────────────────────

def test_user_id(sample_user):
    assert sample_user.user_id == "USR001"

def test_user_name(sample_user):
    assert sample_user.user_name == "ravi_kumar"

def test_user_role(sample_user):
    assert sample_user.role == "CUSTOMER"

def test_user_password(sample_user):
    assert sample_user.password == "hashed_pass_123"

def test_user_role_setter(sample_user):
    sample_user.role = "ADMIN"
    assert sample_user.role == "ADMIN"


# ─────────────────────────────────────────────
# Employee Tests
# ─────────────────────────────────────────────

def test_employee_id(sample_employee):
    assert sample_employee.employee_id == "EMP001"

def test_employee_name(sample_employee):
    assert sample_employee.name == "Anita Sharma"

def test_employee_designation(sample_employee):
    assert sample_employee.designation == "MANAGER"

def test_employee_email(sample_employee):
    assert sample_employee.email == "manager@maverickbank.com"

def test_employee_mobile(sample_employee):
    assert sample_employee.mob_no == "9000000001"

def test_employee_user_id(sample_employee):
    assert sample_employee.user_id == "USR010"


# ─────────────────────────────────────────────
# Beneficiary Tests
# ─────────────────────────────────────────────

def test_beneficiary_id(sample_beneficiary):
    assert sample_beneficiary.beneficiary_id == "BEN001"

def test_beneficiary_payee_name(sample_beneficiary):
    assert sample_beneficiary.payee_name == "Priya Nair"

def test_beneficiary_account_number(sample_beneficiary):
    assert sample_beneficiary.account_number == "1234567890"

def test_beneficiary_ifsc(sample_beneficiary):
    assert sample_beneficiary.ifsc == "SBIN0001234"

def test_beneficiary_customer_id(sample_beneficiary):
    assert sample_beneficiary.customer_id == "CUST001"

def test_beneficiary_payee_name_setter(sample_beneficiary):
    sample_beneficiary.payee_name = "Priya M Nair"
    assert sample_beneficiary.payee_name == "Priya M Nair"


# ─────────────────────────────────────────────
# AgeValidator Tests
# ─────────────────────────────────────────────

def test_age_above_18():
    dob = date(2000, 1, 1)
    assert AgeValidator.is_age_greater_than_18(dob) == True

def test_age_exactly_18():
    today = date.today()
    dob = date(today.year - 18, today.month, today.day)
    assert AgeValidator.is_age_greater_than_18(dob) == True

def test_age_below_18():
    dob = date(2015, 6, 15)
    assert AgeValidator.is_age_greater_than_18(dob) == False
