from db.DbConnection import get_connection


class BeneficiaryRepository:

    @staticmethod
    def find_by_account_id(account_id: int) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT a.id, a.ifsc, c.name
                FROM accounts a
                JOIN customers c ON a.customers_id = c.id
                WHERE a.id = %s AND a.account_status = 'ACTIVE'
                """,
                (account_id,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_internal_by_customer(customer_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, payee_name, account_number
                FROM benificaries
                WHERE customers_id = %s AND ifsc = 'Chennai'
                """,
                (customer_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_external_by_customer(customer_id: int) -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT id, payee_name, account_number, ifsc
                FROM benificaries
                WHERE customers_id = %s AND ifsc != 'Chennai'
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
                SELECT id, payee_name, account_number, ifsc
                FROM benificaries WHERE customers_id = %s
                """,
                (customer_id,)
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(ifsc: str, account_number: int,
               payee_name: str, customer_id: int) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO benificaries (ifsc, account_number, payee_name, customers_id)
                VALUES (%s, %s, %s, %s)
                """,
                (ifsc, account_number, payee_name, customer_id)
            )
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
