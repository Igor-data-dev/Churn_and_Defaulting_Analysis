# main.py

import logging
from config import DB_CONFIG, N_CLIENTES
from db_connection import get_connection        # ✅ corrigido
from schema import recreate_schema
from data_generation import (
    generate_dim_cliente,
    generate_dim_tempo,
    insert_dataframe,
    generate_fato_inadimplencia,
)

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

def main():
    logging.info("🚀 Iniciando processo ETL de inadimplência...")

    # Cria conexão com o banco
    conn = get_connection(DB_CONFIG)
    logging.info("✅ Conexão com o banco estabelecida.")

    # Recria o schema
    recreate_schema(conn)
    logging.info("🧱 Schema recriado com sucesso.")

    # Gera e insere dimensões
    dim_cliente = generate_dim_cliente(N_CLIENTES)
    dim_tempo = generate_dim_tempo()

    insert_dataframe(conn, dim_cliente, "dim_cliente")
    insert_dataframe(conn, dim_tempo, "dim_tempo")
    logging.info("📊 Dimensões inseridas com sucesso.")

    # Gera e insere fato
    generate_fato_inadimplencia(conn)
    logging.info("💾 Fato de inadimplência gerado e inserido.")

    # Encerra a conexão
    conn.close()
    logging.info("🏁 Processo ETL concluído com sucesso.")

if __name__ == "__main__":
    main()
