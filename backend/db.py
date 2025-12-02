import pymysql
from dotenv import load_dotenv
from pymysql.err import MySQLError
import os

load_dotenv()

def create_connection():
    try:
        connection = pymysql.connect(
            host = os.getenv('DB_HOST'),
            user = os.getenv('DB_USER'),
            password = os.getenv('DB_PASSWORD'),
            database = os.getenv('DB_NAME'),
            port=int(os.getenv('DB_PORT')),  # <-- REQUIRED
        )

        # if connection.is_connected():
        #     print("✅ Connected to MySQL Database")

        return connection

    except MySQLError as e:
        print(f" Error while connecting to MySQL: {e}")
        return None

# Initialize a single connection at import time. If connection fails this will be None.
_db_conn = create_connection()

def get_db():
    """Return a live DB connection, creating one if needed.

    This avoids AttributeError when the initial connection failed (None).
    Callers should use `get_db()` instead of relying on a module-level connection
    object that may be None.
    """
    global _db_conn
    if _db_conn is None:
        _db_conn = create_connection()
    if _db_conn is None:
        raise RuntimeError(
            "Database connection is not available. Check DB_HOST, DB_USER, DB_PASSWORD, and DB_NAME in your environment or .env file."
        )
    return _db_conn

# Backwards compatible name (value at import time). Prefer `get_db()`.
db_connect = _db_conn