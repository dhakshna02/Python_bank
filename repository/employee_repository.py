from db.DbConnection import get_connection


class EmployeeRepository:

    @staticmethod
    def find_id_by_user_id(user_id: int) -> int | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT id FROM employees WHERE users_id = %s",
                (user_id,)
            )
            row = cursor.fetchone()
            return row["id"] if row else None
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def find_managers() -> list[dict]:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT id, name, designation FROM employees WHERE designation = 'MANAGER'"
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(designation: str, email: str, mob_no: str,
               name: str, user_id: int) -> int:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO employees (designation, email, mob_no, name, users_id)
                VALUES (%s, %s, %s, %s, %s)
                """,
                (designation, email, mob_no, name, user_id)
            )
            conn.commit()
            return cursor.lastrowid
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
