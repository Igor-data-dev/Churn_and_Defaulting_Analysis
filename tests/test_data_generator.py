# tests/test_data_generator.py
from data_generator import generate_dim_cliente, generate_dim_tempo
import pandas as pd

def test_generate_dim_cliente_structure():
    df = generate_dim_cliente(5)
    assert isinstance(df, pd.DataFrame)
    assert set(df.columns) == {"nome", "idade", "estado", "regiao", "data_cadastro", "segmento"}
    assert len(df) == 5

def test_generate_dim_tempo_values():
    df = generate_dim_tempo()
    assert "dataref" in df.columns
    assert df["dataref"].is_unique
