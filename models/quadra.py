# -*- coding: utf-8 -*-
from sqlalchemy import Column, Integer, String, Text, ForeignKey
from models.database import Base, DB_SCHEMA

class Quadra(Base):
    __tablename__ = 'quadras'
    __table_args__ = {'schema': DB_SCHEMA}

    # GENERATED ALWAYS AS IDENTITY é tratado como autoincrement nativo
    id = Column(Integer, primary_key=True, autoincrement=True)
    cod_quadra = Column(String(50), nullable=False)
    descricao = Column(Text)
    
    # Mapeamento da Chave Estrangeira apontando para o schema e tabela corretos
    empreendimento_id = Column(
        Integer, 
        ForeignKey(f'{DB_SCHEMA}.empreendimentos.id', ondelete='CASCADE'), 
        nullable=False
    )

    def __repr__(self):
        return f"<Quadra(id={self.id}, cod='{self.cod_quadra}', emp_id={self.empreendimento_id})>"