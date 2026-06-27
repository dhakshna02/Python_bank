from decimal import Decimal
from db.DbConnection import get_connection


class TransactionRepository:

    @staticmethod
    def find_by_customer(customer_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT t.id, t.amount, t.balance_after_transcation,
                       t.created_at, t.destination_account, t.remarks,
                       t.transcation_status, t.transcation_type,
                       t.transcationflow, t.source_account
                FROM transcations t
                JOIN accounts a ON t.source_account = a.id
                WHERE a.customers_id = %s
                ORDER BY t.created_at DESC
                """,
                (customer_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(ifsc: str, amount: Decimal, balance_after: Decimal,
               destination: str, remarks: str, status: str,
               txn_type: str, flow: str, source: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO transcations
                (ifsc, amount, balance_after_transcation, created_at,
                 destination_account, remarks, transcation_status,
                 transcation_type, transcationflow, source_account)
                VALUES (%s, %s, %s, NOW(), %s, %s, %s, %s, %s, %s)
                """,
                (ifsc, amount, balance_after, destination, remarks,
                 status, txn_type, flow, source)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
