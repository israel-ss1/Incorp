# -*- coding: utf-8 -*-
import pandas as pd
from sqlalchemy.exc import SQLAlchemyError
from models.database import get_session
from models.vendedor import Vendedor, ContatoVendedor

# ==========================================
# CRUD - VENDEDORES
# ==========================================

def listar_vendedores_df() -> pd.DataFrame:
    """Retorna todos os vendedores como um DataFrame."""
    try:
        with get_session() as session:
            query = session.query(Vendedor)
            df = pd.read_sql(query.statement, session.bind)
            return df
    except SQLAlchemyError as e:
        print(f"Erro ao listar vendedores: {e}")
        return pd.DataFrame()

def criar_vendedor(nome: str, cpf: str, creci: str = "", chave_pix: str = "", status: bool = True) -> tuple[bool, str, int]:
    """
    Insere um novo vendedor. 
    Retorna: (Sucesso booleano, Mensagem, ID do Vendedor criado ou None).
    """
    try:
        with get_session() as session:
            novo_vend = Vendedor(
                nome=nome,
                cpf=cpf,
                creci=creci,
                chave_pix=chave_pix,
                status=status
            )
            session.add(novo_vend)
            session.commit()
            return True, "Vendedor cadastrado com sucesso!", novo_vend.id
    except SQLAlchemyError as e:
        # Pega erro de CPF duplicado (violação de constraint UNIQUE)
        if "unique" in str(e).lower():
             return False, "Este CPF já está cadastrado no sistema.", None
        return False, f"Erro ao criar vendedor: {str(e)}", None

def atualizar_vendedor(vendedor_id: int, nome: str, cpf: str, creci: str = "", chave_pix: str = "", status: bool = True) -> tuple[bool, str]:
    """Atualiza os dados principais do vendedor."""
    try:
        with get_session() as session:
            vend = session.query(Vendedor).filter(Vendedor.id == vendedor_id).first()
            if vend:
                vend.nome = nome
                vend.cpf = cpf
                vend.creci = creci
                vend.chave_pix = chave_pix
                vend.status = status
                session.commit()
                return True, "Dados do vendedor atualizados com sucesso!"
            return False, "Vendedor não encontrado."
    except SQLAlchemyError as e:
        if "unique" in str(e).lower():
             return False, "Este CPF já está sendo usado por outro vendedor."
        return False, f"Erro ao atualizar: {str(e)}"

def excluir_vendedor(vendedor_id: int) -> tuple[bool, str]:
    """
    Exclui um vendedor. O ON DELETE CASCADE do banco (e o delete-orphan do Model) 
    garantem que os contatos dele também sejam apagados automaticamente.
    """
    try:
        with get_session() as session:
            vend = session.query(Vendedor).filter(Vendedor.id == vendedor_id).first()
            if vend:
                session.delete(vend)
                session.commit()
                return True, "Vendedor e seus contatos excluídos com sucesso!"
            return False, "Vendedor não encontrado."
    except SQLAlchemyError as e:
        return False, f"Erro ao excluir: {str(e)}"


# ==========================================
# CRUD - CONTATOS DO VENDEDOR
# ==========================================

def listar_contatos_df(vendedor_id: int) -> pd.DataFrame:
    """Retorna os contatos de um vendedor específico em formato DataFrame."""
    try:
        with get_session() as session:
            query = session.query(ContatoVendedor).filter(ContatoVendedor.vendedor_id == vendedor_id)
            df = pd.read_sql(query.statement, session.bind)
            return df
    except SQLAlchemyError as e:
        print(f"Erro ao listar contatos: {e}")
        return pd.DataFrame()

def adicionar_contato(vendedor_id: int, tipo_contato: str, valor: str, is_principal: bool = False) -> tuple[bool, str]:
    """Adiciona um novo contato (WhatsApp, Email, etc) para um vendedor."""
    try:
        with get_session() as session:
            novo_contato = ContatoVendedor(
                vendedor_id=vendedor_id,
                tipo_contato=tipo_contato,
                valor=valor,
                is_principal=is_principal
            )
            session.add(novo_contato)
            session.commit()
            return True, f"{tipo_contato} adicionado com sucesso!"
    except SQLAlchemyError as e:
        return False, f"Erro ao adicionar contato: {str(e)}"

def excluir_contato(contato_id: int) -> tuple[bool, str]:
    """Remove um contato específico pelo ID."""
    try:
        with get_session() as session:
            contato = session.query(ContatoVendedor).filter(ContatoVendedor.id == contato_id).first()
            if contato:
                session.delete(contato)
                session.commit()
                return True, "Contato removido com sucesso!"
            return False, "Contato não encontrado."
    except SQLAlchemyError as e:
        return False, f"Erro ao remover contato: {str(e)}"