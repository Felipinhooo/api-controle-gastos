from pydantic import BaseModel
from typing import List
from datetime import date
from model.despesa import Despesa
from model.categoria import Categoria


class DespesaSchema(BaseModel):
    """ Define como uma nova despesa a ser inserida deve ser representada
    """
    descricao: str = "Feira da semana"
    valor: float = 85.50
    data: date = date(2026, 12, 5)
    categoria_id: int = 1


class DespesaBuscaSchema(BaseModel):
    """ Define a busca de uma despesa, feita pelo id
    """
    id: int = 1


class DespesaViewSchema(BaseModel):
    """ Define como uma despesa será retornada
    """
    id: int = 1
    descricao: str = "Feira da semana"
    valor: float = 85.50
    data: date = date(2026, 12, 5)
    categoria_id: int = 1
    categoria_nome: str = "Mercado"


class ListagemDespesasSchema(BaseModel):
    """ Define como uma listagem de despesas será retornada
    """
    despesas: List[DespesaViewSchema]


class DespesaDelSchema(BaseModel):
    """ Define o retorno de uma remoção de despesa
    """
    mensagem: str = "Despesa removida"
    id: int = 1


def apresenta_despesa(despesa: Despesa, categoria: Categoria):
    """ Retorna uma representação da despesa seguindo o schema
        DespesaViewSchema
    """
    return {
        "id": despesa.id,
        "descricao": despesa.descricao,
        "valor": despesa.valor,
        "data": despesa.data.isoformat(),
        "categoria_id": categoria.id,
        "categoria_nome": categoria.nome,
    }
