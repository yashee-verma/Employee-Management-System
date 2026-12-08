import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

def connect():
    return mysql.connector.connect(host=os.getenv('DB_HOST','localhost'), port=int(os.getenv('DB_PORT','3306')), user=os.getenv('DB_USER','root'), password=os.getenv('DB_PASSWORD',''), database=os.getenv('DB_NAME','employee_management'), connection_timeout=5)

def execute(sql, params=(), fetch=False):
    conn = connect()
    try:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(sql, params)
            if fetch:
                return cursor.fetchall()
            count = cursor.rowcount
            conn.commit()
            return count
        finally:
            cursor.close()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def initialize():
    execute('''CREATE TABLE IF NOT EXISTS employees (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(150) NOT NULL UNIQUE,
        department VARCHAR(100) NOT NULL,
        designation VARCHAR(100) NOT NULL,
        salary DECIMAL(12,2) NOT NULL CHECK (salary >= 0),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
