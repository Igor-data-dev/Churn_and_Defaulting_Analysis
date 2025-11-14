# schema_creator.py
import logging
from mysql.connector import MySQLConnection

def recreate_schema(conn: MySQLConnection) -> None:
    """Cria (ou recria) o schema as tabelas."""
    cursor = conn.cursor()
    sql_script = """
    DROP TABLE IF EXISTS fato_inadimplencia;
    DROP TABLE IF EXISTS dim_cliente;
    DROP TABLE IF EXISTS dim_tempo;

    CREATE TABLE dim_cliente (
        cliente_id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100),
        idade INT,
        estado VARCHAR(2),
        regiao VARCHAR(20),
        data_cadastro DATE,
        segmento VARCHAR(20)
    );

    CREATE TABLE dim_tempo (
        dataref DATE PRIMARY KEY,
        ano INT,
        mes INT,
        nomemes VARCHAR(20),
        trimestre INT
    );

    CREATE TABLE fato_inadimplencia (
        fato_id BIGINT AUTO_INCREMENT PRIMARY KEY,
        cliente_id INT,
        dataref DATE,
        data_vencimento_fatura DATE,
        produto VARCHAR(50),
        categoria_transacao VARCHAR(50),
        valor_fatura DECIMAL(12,2),
        valor_atrasado DECIMAL(12,2),
        status VARCHAR(10),
        dias_atraso INT,
        FOREIGN KEY (cliente_id) REFERENCES dim_cliente(cliente_id),
        FOREIGN KEY (dataref) REFERENCES dim_tempo(dataref)
    );
    """
    for stmt in sql_script.strip().split(";"):
        if stmt.strip():
            cursor.execute(stmt)
    conn.commit()
    cursor.close()
    logging.info("✅ Schema recriado com sucesso.")
