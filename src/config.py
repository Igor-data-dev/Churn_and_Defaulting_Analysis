'''# config.py
import os
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASS", "**********"),
    "database": os.getenv("DB_NAME", "nubank")
}

N_CLIENTES = 1000
SEED = 42
'''