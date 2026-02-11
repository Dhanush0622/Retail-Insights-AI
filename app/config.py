import os

# Absolute path to app folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Project root (Blend360)
PROJECT_ROOT = os.path.dirname(BASE_DIR)

# SQLite DB
DB_PATH = os.path.join(PROJECT_ROOT, "retail.db")

# ⭐ CSV Folder
CSV_DIR = os.path.join(PROJECT_ROOT, "data")

MODEL = "gpt-4o-mini"
TEMPERATURE = 0
