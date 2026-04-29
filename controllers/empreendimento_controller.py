# -*- coding: utf-8 -*-
import pandas as pd
from sqlalchemy.exc import SQLAlchemyError
from models.database import get_session
from models.empreendimento import Empreendimento

def listar_empreendimentos_df() -> pd.DataFrame:
    """
    Retorna todos os empreendimentos formatados como um DataFrame do Pandas.
    Ideal para ser injetado diretamente no st.dataframe ou st.data_editor.
    """
    try:
        with get_session() as session:
            query = session.query(Empreendimento)
            # Lê diretamente da query compilada usando a conexão da sessão
            df = pd.read_sql(query.statement, session.bind)
            return df
    except SQLAlchemyError as e:
        print(f"Erro ao listar empreendimentos: {e}")
        return pd.DataFrame() # Retorna DataFrame vazio para não quebrar a interface visual

def criar_empreendimento(nome: str, cod_empreendimento: str, descricao: str = "") -> tuple[bool, str]:
    """
    Insere um novo empreendimento no banco de dados.
    Retorna uma tupla: (Sucesso booleano, Mensagem).
    """
    try:
        with get_session() as session:
            novo_emp = Empreendimento(
                nome=nome,
                cod_empreendimento=cod_empreendimento,
                descricao=descricao
            )
            session.add(novo_emp)
            session.commit()
            return True, "Empreendimento criado com sucesso!"
    except SQLAlchemyError as e:
        return False, f"Erro ao criar registro: {str(e)}"

def atualizar_empreendimento(emp_id: int, nome: str, cod_empreendimento: str, descricao: str = "") -> tuple[bool, str]:
    """
    Atualiza os dados de um empreendimento existente com base no seu ID.
    Retorna uma tupla: (Sucesso booleano, Mensagem).
    """
    try:
        with get_session() as session:
            emp = session.query(Empreendimento).filter(Empreendimento.id == emp_id).first()
            
            if emp:
                emp.nome = nome
                emp.cod_empreendimento = cod_empreendimento
                emp.descricao = descricao
                
                session.commit()
                return True, "Empreendimento atualizado com sucesso!"
            return False, "Empreendimento não encontrado para atualização."
    except SQLAlchemyError as e:
        return False, f"Erro ao atualizar registro: {str(e)}"

def excluir_empreendimento(emp_id: int) -> tuple[bool, str]:
    """
    Deleta um empreendimento do banco de dados pelo seu ID.
    Retorna uma tupla: (Sucesso booleano, Mensagem).
    """
    try:
        with get_session() as session:
            emp = session.query(Empreendimento).filter(Empreendimento.id == emp_id).first()
            
            if emp:
                session.delete(emp)
                session.commit()
                return True, "Empreendimento excluído com sucesso!"
            return False, "Empreendimento não encontrado para exclusão."
    except SQLAlchemyError as e:
        return False, f"Erro ao excluir registro: {str(e)}"