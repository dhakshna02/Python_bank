from decimal import Decimal
from datetime import date
from db.DbConnection import get_connection


class LoanRepository:

    @staticmethod
    def find_active_by_customer(customer_id: int) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, loan_status FROM loans
                WHERE customers_id = %s AND loan_status = 'PENDING'
                """,
                (customer_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_approved_by_customer(customer_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, loan_type, requested_loan_amount,
                       approved_loan_amount, intrest_rate, emi, months, loan_status
                FROM loans
                WHERE customers_id = %s AND loan_status = 'APPROVED'
                """,
                (customer_id,)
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
                SELECT l.id, c.name, l.loan_type, l.requested_loan_amount
                FROM loans l
                JOIN customers c ON l.customers_id = c.id
                WHERE l.loan_verifier = %s AND l.loan_status = 'PENDING'
                """,
                (employee_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_unassigned_pending() -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, customers_id, loan_type, requested_loan_amount
                FROM loans WHERE loan_verifier IS NULL AND loan_status = 'PENDING'
                """
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_loan_with_customer(loan_id: int) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT c.name, c.mobile_no, c.mail_id, c.occupation, c.annual_income,
                       c.address, c.pan_no, c.gender,
                       l.loan_type, l.requested_loan_amount, l.months,
                       l.loan_status, l.collatral_status
                FROM loans l
                JOIN customers c ON l.customers_id = c.id
                WHERE l.id = %s
                """,
                (loan_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_collaterals(loan_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT collataralname, collatral_type, collatral_valye, collatral_address
                FROM collatral WHERE loans_id = %s
                """,
                (loan_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_months(loan_id: int) -> int:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT months FROM loans WHERE id = %s",
                (loan_id,)
            )
            row = cursor.fetchone()
            return row["months"]
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_approved_amount(loan_id: int) -> Decimal:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT approved_loan_amount FROM loans WHERE id = %s",
                (loan_id,)
            )
            row = cursor.fetchone()
            return row["approved_loan_amount"]
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create_personal(loan_type: str, months: int,
                        requested_amount: Decimal, customer_id: int) -> int:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO loans
                (loan_balance, approved_at, approved_loan_amount, asset_verifier_id,
                 collatral_status, customer_loan_decision, emi, financial_analyst_id,
                 intrest_rate, loan_status, loan_type, months,
                 requested_loan_amount, risk_rating, customers_id, loan_verifier)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """,
                (0, None, None, None, "NOT_APPLICABLE", None, None,
                 None, None, "PENDING", loan_type, months,
                 requested_amount, None, customer_id, None)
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
    def create_with_collateral(loan_type: str, months: int, requested_amount: Decimal,
                               customer_id: int, collateral_name: str,
                               collateral_address: str, collateral_type: str,
                               collateral_value: Decimal, collateral_doc: str) -> int:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO loans
                (loan_balance, approved_at, approved_loan_amount, asset_verifier_id,
                 collatral_status, customer_loan_decision, emi, financial_analyst_id,
                 intrest_rate, loan_status, loan_type, months,
                 requested_loan_amount, risk_rating, customers_id, loan_verifier)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                """,
                (0, None, None, None, None, None, None, None,
                 None, "PENDING", loan_type, months,
                 requested_amount, None, customer_id, None)
            )
            loan_id = cursor.lastrowid
            cursor.execute(
                """
                INSERT INTO collatral
                (collataralname, collatral_address, collatral_type,
                 collatral_valye, loans_id, collatral_doucment)
                VALUES (%s, %s, %s, %s, %s, %s)
                """,
                (collateral_name, collateral_address, collateral_type,
                 collateral_value, loan_id, collateral_doc)
            )
            conn.commit()
            return loan_id
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def approve(loan_id: int, approved_amount: Decimal,
                interest_rate: Decimal, emi: Decimal) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                UPDATE loans
                SET approved_loan_amount = %s, loan_balance = %s,
                    approved_at = %s, emi = %s, intrest_rate = %s,
                    loan_status = 'APPROVED'
                WHERE id = %s
                """,
                (approved_amount, approved_amount,
                 date.today(), round(emi, 2), interest_rate, loan_id)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def reject(loan_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE loans SET loan_status = 'REJECTED' WHERE id = %s",
                (loan_id,)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def accept_by_customer(loan_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                UPDATE loans
                SET customer_loan_decision = 'ACCEPTED', loan_status = 'ONGOING'
                WHERE id = %s
                """,
                (loan_id,)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def reject_by_customer(loan_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                UPDATE loans
                SET customer_loan_decision = 'REJECTED', loan_status = 'REJECTED'
                WHERE id = %s
                """,
                (loan_id,)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def assign_verifier(loan_id: int, employee_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "UPDATE loans SET loan_verifier = %s WHERE id = %s",
                (employee_id, loan_id)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
