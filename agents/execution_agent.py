import sqlite3
import pandas as pd
from app.config import DB_PATH

def run_sql(sql):

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(sql, conn)

    conn.close()

    return df
