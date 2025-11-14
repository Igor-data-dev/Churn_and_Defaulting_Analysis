# tests/test_db_utils.py
from db_utils import get_connection
from config import DB_CONFIG

def test_connection_open_and_close():
    conn = get_connection(DB_CONFIG)
    assert conn.is_connected()
    conn.close()
    assert not conn.is_connected()
