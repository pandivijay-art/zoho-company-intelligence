import os
import mysql.connector
from mysql.connector import Error

ALLOWED_TABLES = {
    "company", "leadership", "products",
    "locations", "missing_data", "ai_summary"
}

def get_connection():
    """Create a MySQL connection using environment variables."""
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "zoho_company_db"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        connection_timeout=8
    )

def get_table_data(table_name, limit=1000):
    """Read an allowed table without changing database contents."""
    if table_name not in ALLOWED_TABLES:
        raise ValueError("Table is not allowed.")

    connection = get_connection()
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(f"SELECT * FROM `{table_name}` LIMIT %s", (limit,))
        rows = cursor.fetchall()
        return rows
    finally:
        connection.close()

def get_database_snapshot():
    snapshot = {}
    connection = get_connection()
    try:
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")
        existing = {row[0] for row in cursor.fetchall()}
        for table in ALLOWED_TABLES:
            if table in existing:
                cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
                snapshot[table] = int(cursor.fetchone()[0])
            else:
                snapshot[table] = 0
        return snapshot
    finally:
        connection.close()
