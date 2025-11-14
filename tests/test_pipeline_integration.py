# tests/test_pipeline_integration.py
from db_utils import get_connection
from config import DB_CONFIG
from schema_creator import recreate_schema
from data_generator import generate_dim_cliente, generate_dim_tempo, insert_dataframe, generate_fato_inadimplencia

def test_full_etl_pipeline():
    conn = get_connection(DB_CONFIG)
    recreate_schema(conn)

    dim_cliente = generate_dim_cliente(10)
    dim_tempo = generate_dim_tempo()

    insert_dataframe(conn, dim_cliente, "dim_cliente")
    insert_dataframe(conn, dim_tempo, "dim_tempo")
    generate_fato_inadimplencia(conn)

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM fato_inadimplencia")
    count = cursor.fetchone()[0]
    assert count > 0
    conn.close()
