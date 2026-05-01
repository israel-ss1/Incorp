# -*- coding: utf-8 -*-
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from models.database import Base, DB_SCHEMA

class Vendedor(Base):
    __tablename__ = 'vendedor'
    __table_args__ = {'schema': DB_SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(255), nullable=False)
    cpf = Column(String(14), nullable=False, unique=True)
    creci = Column(String(50))
    chave_pix = Column(String(255))
    status = Column(Boolean, default=True)
    data_cadastro = Column(DateTime, server_default=func.now())

    # A mágica do SQLAlchemy: mapeia a relação 1:N
    # cascade="all, delete-orphan" sincroniza a exclusão com o banco
    contatos = relationship("ContatoVendedor", back_populates="vendedor", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Vendedor(id={self.id}, nome='{self.nome}')>"

class ContatoVendedor(Base):
    __tablename__ = 'contatos_vendedor'
    __table_args__ = {'schema': DB_SCHEMA}

    id = Column(Integer, primary_key=True, autoincrement=True)
    vendedor_id = Column(Integer, ForeignKey(f'{DB_SCHEMA}.vendedor.id', ondelete='CASCADE'), nullable=False)
    tipo_contato = Column(String(50), nullable=False)
    valor = Column(String(255), nullable=False)
    is_principal = Column(Boolean, default=False)

    # Relacionamento inverso para acessar o dono do contato
    vendedor = relationship("Vendedor", back_populates="contatos")

    def __repr__(self):
        return f"<Contato(tipo='{self.tipo_contato}', valor='{self.valor}')>"