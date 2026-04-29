# -*- coding: utf-8 -*-
import streamlit as st
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base # <-- Importação do declarative_base adicionada aqui!

# 1. Criação do Base do ORM (A peça que estava faltando ser exportada)
Base = declarative_base()

@st.cache_resource
def init_connection():
    """Inicializa a conexão com o banco de dados usando os dados do secrets."""
    try:
        creds = st.secrets["connections"]["postgresql"]
        
        # Captura o schema (usa 'public' como fallback)
        schema = creds.get("schema", "public")
        
        user = creds["username"]     
        pwd = creds["password"]      
        host = creds["host"]         
        port = int(creds["port"])    
        db = creds["database"]       

        ssl_mode = "disable" if host in ["localhost", "127.0.0.1"] else "require"
        connection_url = f"postgresql+psycopg2://{user}:{pwd}@{host}:{port}/{db}?sslmode={ssl_mode}"

        engine = create_engine(
            connection_url,
            connect_args={
                "gssencmode": "disable",
                "connect_timeout": 10
            },
            pool_pre_ping=True
        )
        
        return engine, schema

    except Exception as e:
        st.error(f"Erro na configuração do banco: {e}")
        return None, None

# 2. Inicializa e exporta o engine e o schema dinâmico
engine, DB_SCHEMA = init_connection()

# 3. Configura e exporta o criador de sessões
SessionLocal = sessionmaker(bind=engine)

def get_session():
    """Retorna uma nova sessão para ser usada nos controllers."""
    return SessionLocal()