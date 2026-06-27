from decimal import Decimal
from datetime import date
from db.DbConnection import get_connection


class AccountRepository:

    @staticmethod
    def find_active_by_customer(customer_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, balance, account_type
                FROM accounts
                WHERE customers_id = %s AND account_status = 'ACTIVE'
                """,
                (customer_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_all_by_customer(customer_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, account_type, account_status, balance, account_branch, ifsc
                FROM accounts WHERE customers_id = %s
                """,
                (customer_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_by_id(account_id: int) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT id, balance FROM accounts WHERE id = %s AND account_status = 'ACTIVE'",
                (account_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_pending_unassigned() -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, customers_id, account_type
                FROM accounts WHERE account_verified_by_employee IS NULL
                """
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_pending_by_employee(employee_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT a.id, c.name, a.account_type
                FROM accounts a
                JOIN customers c ON a.customers_id = c.id
                WHERE a.account_verified_by_employee = %s
                  AND a.account_opening_status = 'PENDING'
                """,
                (employee_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_full_details(account_id: int, employee_id: int) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT a.id AS account_id, a.account_type,
                       c.id AS customer_id, c.name, c.date_of_birth, c.gender,
                       c.mobile_no, c.mail_id, c.occupation, c.annual_income,
                       c.address, c.pan_no
                FROM accounts a
                JOIN customers c ON a.customers_id = c.id
                WHERE a.id = %s AND a.account_verified_by_employee = %s
                """,
                (account_id, employee_id)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(account_type: str, customer_id: int) -> int:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO accounts
                (account_opening_status, account_status, account_type,
                 balance, customers_id, account_branch, ifsc)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """,
                ("PENDING", "INACTIVE", account_type, 0.00,
                 customer_id, "Maverick_Bank_Main_Branch", "Chennai")
            )
            conn.commit()
            return cursor.lastrowid
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update_balance(account_id: int, new_balance: Decimal) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE accounts SET balance = %s WHERE id = %s",
                (new_balance, account_id)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def assign_employee(account_id: int, employee_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE accounts SET account_verified_by_employee = %s WHERE id = %s",
                (employee_id, account_id)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def approve(account_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            today = date.today()
            cursor.execute(
                """
                UPDATE accounts
                SET account_opening_status = 'APPROVED',
                    account_status = 'ACTIVE',
                    open_date = %s,
                    account_verified_date = %s
                WHERE id = %s
                """,
                (today, today, account_id)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def reject(account_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE accounts SET account_opening_status = 'REJECTED' WHERE id = %s",
                (account_id,)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
