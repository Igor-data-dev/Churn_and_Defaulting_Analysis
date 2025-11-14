# data_generator.py
import numpy as np
import pandas as pd
from faker import Faker
from datetime import datetime
from mysql.connector import MySQLConnection
import logging

def generate_dim_cliente(n: int) -> pd.DataFrame:
    fake = Faker("pt_BR")
    np.random.seed(42)
    clientes = pd.DataFrame({
        "nome": [fake.name() for _ in range(n)],
        "idade": np.random.randint(18, 70, n),
        "estado": np.random.choice(["SP", "RJ", "MG", "BA", "RS"], n),
        "regiao": np.random.choice(["Sul", "Sudeste", "Nordeste"], n),
        "data_cadastro": pd.to_datetime(np.random.choice(pd.date_range("2018-01-01", "2023-12-31"), n)),
        "segmento": np.random.choice(["Básico", "Premium", "VIP"], n),
    })
    return clientes

def generate_dim_tempo() -> pd.DataFrame:
    datas = pd.date_range("2024-09-30", "2025-09-30", freq="MS")
    dim_tempo = pd.DataFrame({
        "dataref": datas,
        "ano": datas.year,
        "mes": datas.month,
        "nomemes": datas.strftime("%B"),
        "trimestre": ((datas.month - 1) // 3) + 1,
    })
    return dim_tempo

def insert_dataframe(conn: MySQLConnection, df: pd.DataFrame, table: str):
    cursor = conn.cursor()
    cols = ",".join(df.columns)
    placeholders = ",".join(["%s"] * len(df.columns))
    query = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"
    cursor.executemany(query, [tuple(row) for row in df.to_numpy()])
    conn.commit()
    cursor.close()
    logging.info(f"✅ Dados inseridos em {table} ({len(df)} linhas).")

def generate_fato_inadimplencia(conn: MySQLConnection):
    cursor = conn.cursor()
    cursor.execute("SELECT cliente_id FROM dim_cliente")
    cliente_ids = [row[0] for row in cursor.fetchall()]
    cursor.close()

    datas = pd.date_range("2024-09-30", "2025-09-30", freq="MS")
    categorias = ["Alimentação", "Transporte", "Serviços", "Lazer"]
    produtos = ["Cartão Crédito", "Empréstimo", "Financiamento"]

    fatos = []
    for dataref in datas:
        for cid in cliente_ids:
            valor_fatura = float(round(np.random.normal(800, 300), 2))
            status = np.random.choice(["Yes", "No"], p=[0.15, 0.85])
            dias_atraso = np.random.randint(1, 90) if status == "Yes" else 0
            valor_atrasado = round(valor_fatura * np.random.uniform(0.5, 1.0), 2) if status == "Yes" else 0
            categoria = np.random.choice(categorias)
            produto = np.random.choice(produtos)
            data_vencimento = datetime(dataref.year, dataref.month, 10).date()
            fatos.append((cid, dataref.date(), data_vencimento, produto, categoria, valor_fatura, valor_atrasado, status, dias_atraso))

    cursor = conn.cursor()
    cursor.executemany("""
    INSERT INTO fato_inadimplencia
    (cliente_id, dataref, data_vencimento_fatura, produto, categoria_transacao, valor_fatura, valor_atrasado, status, dias_atraso)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """, fatos)
    conn.commit()
    cursor.close()
    logging.info("✅ Fato_inadimplencia populada com sucesso.")
    