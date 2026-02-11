import os
import sqlite3
import pandas as pd
from app.config import DB_PATH, CSV_DIR


def ingest():
    """
    Ingest all CSV files from CSV_DIR into a unified SQLite table: sales
    """

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Check if sales table already exists
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='sales';
    """)

    if cursor.fetchone():
        print("✅ Sales table already exists. Skipping ingestion.")
        conn.close()
        return

    if not os.path.exists(CSV_DIR):
        raise Exception(f"CSV_DIR not found: {CSV_DIR}")

    files = [f for f in os.listdir(CSV_DIR) if f.endswith(".csv")]

    if not files:
        raise Exception("❌ No CSV files found in CSV_DIR")

    dfs = []

    for file in files:
        file_path = os.path.join(CSV_DIR, file)
        print(f"Ingesting {file_path}")

        df = pd.read_csv(file_path, low_memory=False)

        # Normalize column names
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_", regex=False)
            .str.replace("-", "_", regex=False)
            .str.replace("/", "_", regex=False)
        )



        # Track source file (VERY useful)
        df["data_source"] = file

        dfs.append(df)

    sales_df = pd.concat(dfs, ignore_index=True)

    sales_df.to_sql("sales", conn, if_exists="replace", index=False)

    print("✅ SALES table created successfully")

    conn.close()
