from sqlalchemy import Column, String, Integer, DateTime, Float, Date, ForeignKey
from datetime import datetime, date

from model import Base


class Despesa(Base):
    __tablename__ = 'despesa'

    id = Column("pk_despesa", Integer, primary_key=True)
    descricao = Column(String(140))
    valor = Column(Float)
    data = Column(Date)
    data_insercao = Column(DateTime, default=datetime.now)

    # Chave estrangeira: guarda o id da categoria a que a despesa pertence.
    categoria = Column(Integer, ForeignKey("categoria.pk_categoria"), nullable=False)

    def __init__(self, descricao: str, valor: float, data: date):
        """
        Cria uma Despesa

        Arguments:
            descricao: o que foi comprado ou pago.
            valor: quanto custou, em reais.
            data: dia em que o gasto aconteceu.
        """
        self.descricao = descricao
        self.valor = valor
        self.data = data
