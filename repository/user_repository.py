from db.DbConnection import get_connection


class UserRepository:

    @staticmethod
    def find_by_username(username: str) -> dict | None:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT * FROM users WHERE user_name = %s",
                (username,)
            )
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def create(password: str, role: str, username: str) -> int:
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO users (created_at, updated_at, password, role, user_name)
                VALUES (NOW(), NOW(), %s, %s, %s)
                """,
                (password, role, username)
            )
            conn.commit()
            return cursor.lastrowid
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
            conn.close()
