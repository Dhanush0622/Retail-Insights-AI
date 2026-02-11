import sqlite3
from app.config import DB_PATH

def get_schema():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("PRAGMA table_info(sales)")
    cols = cursor.fetchall()

    conn.close()

    if not cols:
        raise Exception("Sales table missing. Run ingestion first.")

    schema = "\n".join(
        [f"{col[1]} ({col[2]})" for col in cols]
    )

    return schema
