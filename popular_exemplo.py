"""Preenche o banco com dados de exemplo, para testar e gravar o vídeo.

Uso:  python popular_exemplo.py
Atenção: apaga as categorias e despesas que já existem.
"""
from datetime import date, timedelta

from model import Session, Categoria, Despesa

hoje = date.today()
session = Session()

# apaga o que já existe (primeiro as despesas, por causa da chave estrangeira)
session.query(Despesa).delete()
session.query(Categoria).delete()

# cria as categorias: (nome, limite mensal)
mercado = Categoria("Mercado", 900.00)
transporte = Categoria("Transporte", 300.00)
lazer = Categoria("Lazer", 200.00)
moradia = Categoria("Moradia", 1800.00)
saude = Categoria("Saúde")  # sem limite

# cria as despesas: (descrição, valor, data) e liga cada uma à sua categoria
moradia.adiciona_despesa(Despesa("Aluguel", 1650.00, hoje - timedelta(days=1)))
mercado.adiciona_despesa(Despesa("Feira da semana", 96.40, hoje - timedelta(days=2)))
mercado.adiciona_despesa(Despesa("Supermercado do mês", 512.75, hoje - timedelta(days=6)))
mercado.adiciona_despesa(Despesa("Padaria", 23.90, hoje - timedelta(days=3)))
transporte.adiciona_despesa(Despesa("Uber para o trabalho", 34.50, hoje - timedelta(days=2)))
transporte.adiciona_despesa(Despesa("Recarga do cartão de ônibus", 120.00, hoje - timedelta(days=9)))
lazer.adiciona_despesa(Despesa("Cinema", 64.00, hoje - timedelta(days=4)))
lazer.adiciona_despesa(Despesa("Show de sexta", 180.00, hoje - timedelta(days=5)))
saude.adiciona_despesa(Despesa("Farmácia", 47.30, hoje - timedelta(days=7)))
# algumas despesas de uns 30 a 40 dias atrás, para ver o mês anterior
mercado.adiciona_despesa(Despesa("Supermercado", 430.10, hoje - timedelta(days=35)))
moradia.adiciona_despesa(Despesa("Aluguel", 1650.00, hoje - timedelta(days=31)))
transporte.adiciona_despesa(Despesa("Gasolina", 210.00, hoje - timedelta(days=38)))
lazer.adiciona_despesa(Despesa("Restaurante", 92.00, hoje - timedelta(days=40)))

session.add_all([mercado, transporte, lazer, moradia, saude])
session.commit()
print("Dados de exemplo criados: 5 categorias e 13 despesas.")
