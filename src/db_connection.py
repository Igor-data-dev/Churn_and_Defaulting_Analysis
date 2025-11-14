# db_utils.py
import mysql.connector
from mysql.connector import MySQLConnection
from typing import Dict, Any
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def get_connection(config: Dict[str, Any]) -> MySQLConnection:
    """Cria conexão com o banco MySQL."""
    try:
        conn = mysql.connector.connect(**config)
        logging.info("✅ Conexão estabelecida com sucesso.")
        return conn
    except mysql.connector.Error as e:
        logging.error(f"Erro ao conectar ao MySQL: {e}")
        raise
