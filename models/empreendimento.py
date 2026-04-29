# -*- coding: utf-8 -*-
from sqlalchemy import Column, Integer, String, Text
from models.database import Base, DB_SCHEMA

class Empreendimento(Base):
    __tablename__ = 'empreendimentos'
    __table_args__ = {'schema': DB_SCHEMA} 

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(255), nullable=False)
    descricao = Column(Text) 
    
    cod_empreendimento = Column(String(255), nullable=False)

    def __repr__(self):
        return f"<Empreendimento(id={self.id}, nome='{self.nome}', cod='{self.cod_empreendimento}')>"