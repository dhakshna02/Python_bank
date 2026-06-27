"""
auth_service.py — Authentication logic with JWT token integration.
"""
import logging

from repository.user_repository import UserRepository
from repository.customer_repository import CustomerRepository
from repository.employee_repository import EmployeeRepository
from util.jwt_utils import generate_token, invalidate_token
from exceptions.custom_exceptions import (
    UserNotFoundException,
    DuplicateUserException,
    UnauthorizedAccessException,
    InvalidCredentialsException
)

logger = logging.getLogger("maverick_bank.auth_service")


class AuthService:

    @staticmethod
    def login(username: str, password: str) -> dict | None:
        """
        Validates credentials, generates a JWT token, and returns the
        user dict (with role, id, and token), or None if invalid.
        """
        logger.info("Login attempt for username='%s'", username)

        user = UserRepository.find_by_username(username)
        if user is None:
            logger.warning("Login failed — username '%s' not found", username)
            raise InvalidCredentialsException()
        

        if user["password"] != password:
            logger.warning("Login failed — username '%s' not found", username)
            raise InvalidCredentialsException()  # Keep return None for wrong password (handled by controller)

        token = generate_token(user["id"], user["user_name"], user["role"])
        logger.info("Login successful for user '%s' (role=%s)", username, user["role"])

        return {
            "id": user["id"],
            "role": user["role"],
            "username": user["user_name"],
            "token": token,
        }

    @staticmethod
    def signup_customer(name, mobile_no, mail_id, address, dob,
                        gender, occupation, annual_income,
                        username, password) -> int:
        logger.info("Signup attempt for new customer username='%s'", username)

        # Check duplicate username
        existing = UserRepository.find_by_username(username)
        if existing:
            logger.warning("Signup failed — username '%s' already exists", username)
            raise DuplicateUserException(username)

        try:
            user_id = UserRepository.create(password, "CUSTOMER", username)
            CustomerRepository.create(
                dob, address, annual_income, gender,
                mail_id, mobile_no, name, occupation, user_id
            )
            logger.info("Customer registered successfully: user_id=%d, username='%s'",
                        user_id, username)
            return user_id
        except DuplicateUserException:
            raise
        except Exception as e:
            logger.error("Signup failed for username='%s': %s", username, str(e))
            raise

    @staticmethod
    def logout() -> None:
        """Invalidate the current JWT session."""
        invalidate_token()
        logger.info("User logged out — token invalidated")

    @staticmethod
    def get_customer_id(user_id: int) -> int | None:
        cid = CustomerRepository.find_id_by_user_id(user_id)
        if cid is None:
            logger.warning("No customer found for user_id=%d", user_id)
        return cid

    @staticmethod
    def get_employee_id(user_id: int) -> int | None:
        eid = EmployeeRepository.find_id_by_user_id(user_id)
        if eid is None:
            logger.warning("No employee found for user_id=%d", user_id)
        return eid
