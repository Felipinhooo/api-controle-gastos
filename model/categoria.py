from sqlalchemy import Column, String, Integer, DateTime, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from model import Base, Despesa


class Categoria(Base):
    __tablename__ = 'categoria'

    id = Column("pk_categoria", Integer, primary_key=True)
    nome = Column(String(60), unique=True)
    limite = Column(Float)
    data_insercao = Column(DateTime, default=datetime.now)

    despesas = relationship("Despesa")

    def __init__(self, nome: str, limite: Union[float, None] = None):
        """
        Cria uma Categoria

        Arguments:
            nome: nome da categoria (ex.: Mercado).
            limite: quanto se pretende gastar por mês nessa categoria.
        """
        self.nome = nome
        self.limite = limite

    def adiciona_despesa(self, despesa: Despesa):
        """ Adiciona uma nova despesa à categoria
        """
        self.despesas.append(despesa)
