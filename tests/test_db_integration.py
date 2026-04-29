# -*- coding: utf-8 -*-
import pytest
from sqlalchemy import text
import pandas as pd
from models.database import engine, DB_SCHEMA

def test_database_connection():
    """Verifica se o engine consegue abrir uma conexão física com o banco."""
    assert engine is not None, "O engine do banco não foi inicializado."
    
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1;")).fetchone()
        assert result[0] == 1, "Falha na validação de ping do PostgreSQL."

def test_schema_e_tabela_lotes():
    """Verifica se o schema configurado existe e se a tabela 'lotes' pode ser lida."""
    assert DB_SCHEMA is not None, "A variável DB_SCHEMA não foi carregada do secrets."
    
    with engine.connect() as conn:
        # Puxa apenas 1 registro para o teste ser rápido
        query = text(f"SELECT * FROM {DB_SCHEMA}.lotes LIMIT 1;")
        df_lotes = pd.read_sql(query, conn)
        
        # Valida se o Pandas conseguiu montar o DataFrame sem erro de SQL
        assert isinstance(df_lotes, pd.DataFrame), "O retorno não é um DataFrame válido."
        # Aqui, dependendo do seu rigor, você pode até testar colunas específicas:
        # assert 'status' in df_lotes.columns