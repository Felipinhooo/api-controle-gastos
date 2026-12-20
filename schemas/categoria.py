from pydantic import BaseModel
from typing import Optional, List
from model.categoria import Categoria


class CategoriaSchema(BaseModel):
    """ Define como uma nova categoria a ser inserida deve ser representada
    """
    nome: str = "Mercado"
    # opcional: se não for enviado, a categoria fica sem limite
    limite: Optional[float] = None


class CategoriaBuscaSchema(BaseModel):
    """ Define a busca de uma categoria, feita pelo id
    """
    id: int = 1


class CategoriaViewSchema(BaseModel):
    """ Define como uma categoria será retornada
    """
    id: int = 1
    nome: str = "Mercado"
    limite: Optional[float] = 800.00
    total_despesas: int = 3


class ListagemCategoriasSchema(BaseModel):
    """ Define como uma listagem de categorias será retornada
    """
    categorias: List[CategoriaViewSchema]


class CategoriaDelSchema(BaseModel):
    """ Define o retorno de uma remoção de categoria
    """
    mensagem: str = "Categoria removida"
    nome: str = "Mercado"


def apresenta_categoria(categoria: Categoria):
    """ Retorna uma representação da categoria seguindo o schema
        CategoriaViewSchema
    """
    return {
        "id": categoria.id,
        "nome": categoria.nome,
        "limite": categoria.limite,
        "total_despesas": len(categoria.despesas),
    }


def apresenta_categorias(categorias: List[Categoria]):
    """ Retorna uma representação da listagem de categorias seguindo o schema
        ListagemCategoriasSchema
    """
    result = []
    for categoria in categorias:
        result.append(apresenta_categoria(categoria))

    return {"categorias": result}
