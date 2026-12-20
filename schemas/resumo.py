from pydantic import BaseModel
from typing import Optional, List


class MesBuscaSchema(BaseModel):
    """ Define a escolha do mês (de 1 a 12) e do ano a consultar.
        Se não forem informados, vale o mês atual (no resumo) ou
        todos os meses (na listagem de despesas).
    """
    mes: Optional[int] = None
    ano: Optional[int] = None


class ResumoCategoriaSchema(BaseModel):
    """ Define como aparece cada categoria no resumo do mês
    """
    nome: str = "Mercado"
    gasto: float = 640.00
    limite: Optional[float] = 800.00
    percentual: Optional[float] = 80.0
    situacao: str = "atenção"


class ResumoSchema(BaseModel):
    """ Define como o resumo do mês será retornado
    """
    mes: int = 12
    ano: int = 2026
    total: float = 1520.00
    categorias: List[ResumoCategoriaSchema]
