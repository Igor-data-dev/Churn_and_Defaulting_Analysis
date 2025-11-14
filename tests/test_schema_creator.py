# tests/test_schema_creator.py
from db_utils import get_connection
from config import DB_CONFIG
from schema_creator import recreate_schema

def test_schema_tables_exist():
    conn = get_connection(DB_CONFIG)
    recreate_schema(conn)
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES;")
    tables = {row[0] for row in cursor.fetchall()}
    expected = {"dim_cliente", "dim_tempo", "fato_inadimplencia"}
    assert expected.issubset(tables)
    conn.close()
