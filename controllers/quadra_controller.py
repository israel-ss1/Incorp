# -*- coding: utf-8 -*-
import pandas as pd
from sqlalchemy.exc import SQLAlchemyError
from models.database import get_session
from models.quadra import Quadra
from models.empreendimento import Empreendimento

def listar_quadras_df() -> pd.DataFrame:
    """
    Retorna as quadras já unidas com o nome do Empreendimento associado.
    Isso é fundamental para exibir dados amigáveis na tabela visual.
    """
    try:
        with get_session() as session:
            # Selecionamos as colunas da Quadra e o Nome do Empreendimento
            query = session.query(
                Quadra.id,
                Quadra.cod_quadra,
                Quadra.descricao,
                Quadra.empreendimento_id,
                Empreendimento.nome.label('empreendimento_nome') # Alias para facilitar no Pandas
            ).join(
                Empreendimento, 
                Quadra.empreendimento_id == Empreendimento.id
            )
            
            df = pd.read_sql(query.statement, session.bind)
            return df
    except SQLAlchemyError as e:
        print(f"Erro ao listar quadras: {e}")
        return pd.DataFrame()

def criar_quadra(cod_quadra: str, empreendimento_id: int, descricao: str = "") -> tuple[bool, str]:
    """Insere uma nova quadra vinculada a um empreendimento."""
    try:
        with get_session() as session:
            nova_quadra = Quadra(
                cod_quadra=cod_quadra,
                empreendimento_id=empreendimento_id,
                descricao=descricao
            )
            session.add(nova_quadra)
            session.commit()
            return True, "Quadra cadastrada com sucesso!"
    except SQLAlchemyError as e:
        return False, f"Erro ao criar quadra: {str(e)}"

def atualizar_quadra(quadra_id: int, cod_quadra: str, empreendimento_id: int, descricao: str = "") -> tuple[bool, str]:
    """Atualiza os dados de uma quadra existente."""
    try:
        with get_session() as session:
            quadra = session.query(Quadra).filter(Quadra.id == quadra_id).first()
            
            if quadra:
                quadra.cod_quadra = cod_quadra
                quadra.empreendimento_id = empreendimento_id
                quadra.descricao = descricao
                
                session.commit()
                return True, "Quadra atualizada com sucesso!"
            return False, "Quadra não encontrada."
    except SQLAlchemyError as e:
        return False, f"Erro ao atualizar quadra: {str(e)}"

def excluir_quadra(quadra_id: int) -> tuple[bool, str]:
    """Remove uma quadra pelo seu ID."""
    try:
        with get_session() as session:
            quadra = session.query(Quadra).filter(Quadra.id == quadra_id).first()
            
            if quadra:
                session.delete(quadra)
                session.commit()
                return True, "Quadra excluída com sucesso!"
            return False, "Quadra não encontrada."
    except SQLAlchemyError as e:
        return False, f"Erro ao excluir quadra: {str(e)}"