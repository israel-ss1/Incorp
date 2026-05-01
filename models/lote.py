# -*- coding: utf-8 -*-
from sqlalchemy import Column, Integer, String, Numeric, Date, ForeignKey
from geoalchemy2 import Geometry # <-- Nova importação para suporte geoespacial
from models.database import Base, DB_SCHEMA

# Mapeamento da tabela auxiliar de Status
class StatusVenda(Base):
    __tablename__ = 'status_venda'
    __table_args__ = {'schema': DB_SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    status_venda = Column(String(20), nullable=False)

# Mapeamento da tabela principal
class Lote(Base):
    __tablename__ = 'lotes'
    __table_args__ = {'schema': DB_SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    quadra_id = Column(Integer, ForeignKey(f'{DB_SCHEMA}.quadras.id', ondelete='CASCADE'), nullable=False)
    numero_unidade = Column(String(50), nullable=False)
    codigo_unidade = Column(String(50), nullable=False)
    area_m2 = Column(Numeric(12, 2), nullable=False)
    
    # FK Status (SET NULL permite que o status seja apagado sem deletar o lote)
    status_id = Column(Integer, ForeignKey(f'{DB_SCHEMA}.status_venda.id', ondelete='SET NULL'))
    
    valor_venda = Column(Numeric(15, 2))
    frente = Column(Numeric(10, 2))
    fundo = Column(Numeric(10, 2))
    esquerda = Column(Numeric(10, 2))
    direita = Column(Numeric(10, 2))
    data_ultimo_status = Column(Date)
    
    # FK Vendedor 
    vendedor_id_reserva = Column(Integer, ForeignKey(f'{DB_SCHEMA}.vendedor.id', ondelete='SET NULL'))

    # Nova coluna geográfica
    # srid=4326 garante a sincronia com o padrão mundial de mapas (GPS)
    geom = Column(Geometry('POLYGON', srid=4326)) 

    def __repr__(self):
        # Atualizado para mostrar rapidamente se o lote já tem um desenho no mapa atrelado a ele
        return f"<Lote(codigo='{self.codigo_unidade}', tem_geo={self.geom is not None})>"