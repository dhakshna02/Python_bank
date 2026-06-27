from db.DbConnection import get_connection


class CustomerRepository:

    @staticmethod
    def find_id_by_user_id(user_id: int) -> int | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT id FROM customers WHERE users_id = %s",
                (user_id,)
            )
            row = cursor.fetchone()
            return row["id"] if row else None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(dob, address, annual_income, gender, mail_id,
               mobile_no, name, occupation, user_id) -> int:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO customers
                (date_of_birth, address, annual_income, gender,
                 mail_id, mobile_no, name, occupation, users_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (dob, address, annual_income, gender,
                 mail_id, mobile_no, name, occupation, user_id)
            )
            conn.commit()
            return cursor.lastrowid
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
