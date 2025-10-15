import sqlite3
import os

def get_conn(db_path="carbon_tracker.db") -> sqlite3.Connection:
    base = os.path.dirname(db_path)
    if base:
        os.makedirs(base, exist_ok=True)
    conn = sqlite3.connect(db_path, check_same_thread=False)
    return conn
