"""
db.py – MySQL connection helper for EasyPay.
"""

import mysql.connector
from mysql.connector import Error


DB_CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "user":     "root",
    "password": "Dhak$hna02",      
    "database": "python_bank",
}

def get_connection():

    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        raise ConnectionError(f"[DB] Cannot connect to MySQL: {e}")
