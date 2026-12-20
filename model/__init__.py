"""Liga a API ao banco SQLite e cria as tabelas na primeira execução."""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from model.base import Base
from model.despesa import Despesa
from model.categoria import Categoria

# o arquivo do banco fica na pasta "database", criada se ainda não existir
PASTA_BANCO = "database"
os.makedirs(PASTA_BANCO, exist_ok=True)
ENDERECO_BANCO = f"sqlite:///{PASTA_BANCO}/db.sqlite3"

# motor de conexão com o SQLite
motor = create_engine(ENDERECO_BANCO)

# fábrica de sessões: cada rota abre uma com "with Session() as session"
Session = sessionmaker(bind=motor)

# cria as tabelas "categoria" e "despesa" se elas ainda não existirem
Base.metadata.create_all(motor)
