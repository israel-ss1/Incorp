# -*- coding: utf-8 -*-
import pandas as pd
from datetime import date
from sqlalchemy.exc import SQLAlchemyError
from models.database import get_session
from models.lote import Lote, StatusVenda
from models.quadra import Quadra
from models.vendedor import Vendedor

def listar_lotes_df() -> pd.DataFrame:
    """Retorna os lotes com os nomes das chaves estrangeiras já resolvidos."""
    try:
        with get_session() as session:
            query = session.query(
                Lote.id,
                Lote.codigo_unidade,
                Lote.area_m2,
                Lote.valor_venda,
                Quadra.cod_quadra.label('quadra'),
                StatusVenda.status_venda.label('status'),
                Vendedor.nome.label('vendedor_reserva')
            ).join(Quadra, Lote.quadra_id == Quadra.id)\
             .outerjoin(StatusVenda, Lote.status_id == StatusVenda.id)\
             .outerjoin(Vendedor, Lote.vendedor_id_reserva == Vendedor.id)
            
            return pd.read_sql(query.statement, session.bind)
    except SQLAlchemyError as e:
        print(f"Erro ao listar lotes: {e}")
        return pd.DataFrame()

def criar_lote(quadra_id: int, num_unidade: str, area: float, frente: float, fundo: float, esquerda: float, direita: float, valor: float) -> tuple[bool, str]:
    """Cria o lote concatenando o código da quadra automaticamente."""
    try:
        with get_session() as session:
            quadra = session.query(Quadra).filter(Quadra.id == quadra_id).first()
            if not quadra:
                return False, "Quadra inválida."
            
            # REGRA DE NEGÓCIO: Concatenação
            cod_gerado = f"{quadra.cod_quadra}-{num_unidade}"
            
            novo_lote = Lote(
                quadra_id=quadra_id,
                numero_unidade=num_unidade,
                codigo_unidade=cod_gerado,
                area_m2=area,
                frente=frente,
                fundo=fundo,
                esquerda=esquerda,
                direita=direita,
                valor_venda=valor,
                status_id=1, # Pressupõe que ID 1 seja 'Disponível' na sua tabela status_venda
                data_ultimo_status=date.today()
            )
            session.add(novo_lote)
            session.commit()
            return True, f"Lote {cod_gerado} gerado com sucesso!"
    except SQLAlchemyError as e:
        return False, f"Erro ao salvar: {str(e)}"

# --- Funções Auxiliares para a Interface ---
def buscar_opcoes_quadras() -> dict:
    with get_session() as session:
        return {q.id: q.cod_quadra for q in session.query(Quadra).all()}