"""Liga a API ao banco SQLite e cria as tabelas na primeira execução."""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from model.base import Base
from model.despesa import Despesa
from model.categoria import Categoria

PASTA_BANCO = "database"
os.makedirs(PASTA_BANCO, exist_ok=True)
ENDERECO_BANCO = f"sqlite:///{PASTA_BANCO}/db.sqlite3"

motor = create_engine(ENDERECO_BANCO)

Session = sessionmaker(bind=motor)

Base.metadata.create_all(motor)
