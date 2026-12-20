# Bolso em Dia — API

API do **Bolso em Dia**, um controle de gastos pessoais. Você cadastra **categorias** (Mercado, Transporte, Lazer…) com um **limite mensal**, registra suas **despesas** e consulta um **resumo de cada mês** que mostra quanto do limite de cada categoria já foi usado.

Feita em **Python + Flask**, com banco **SQLite** e documentação **Swagger** (flask-openapi3).

> Front-end: repositório `front-controle-gastos`.

## Rotas

| Método | Rota | O que faz |
|--------|------|-----------|
| POST | `/categoria` | Cadastra uma categoria (nome e limite opcional) |
| GET | `/categorias` | Lista as categorias |
| DELETE | `/categoria?id=` | Remove uma categoria e as despesas dela |
| POST | `/despesa` | Registra uma despesa em uma categoria |
| GET | `/despesas?mes=&ano=` | Lista as despesas do mês informado (sem `mes` e `ano`, lista todas), das mais recentes para as mais antigas |
| DELETE | `/despesa?id=` | Remove uma despesa |
| GET | `/resumo?mes=&ano=` | Gasto do mês por categoria e situação do limite (sem `mes` e `ano`, usa o mês atual) |

Banco com duas tabelas relacionadas: **categoria** (1) → **despesa** (N).

## Como executar

Pré-requisito: **Python 3.10 ou mais novo**.

1. Clone o repositório e entre na pasta:
   ```
   git clone https://github.com/Felipinhooo/api-controle-gastos.git
   cd api-controle-gastos
   ```
2. Crie e ative um ambiente virtual:
   ```
   python -m venv env
   env\Scripts\activate
   ```
   (Linux/macOS: `source env/bin/activate`)
3. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
4. (Opcional) Carregue dados de exemplo — **apaga** os dados existentes:
   ```
   python popular_exemplo.py
   ```
5. Inicie a API **de dentro da pasta do projeto**:
   ```
   flask run --host 0.0.0.0 --port 5000
   ```
6. Abra [http://localhost:5000](http://localhost:5000) e escolha **Swagger** para ver e testar as rotas.

O banco é criado automaticamente em `database/db.sqlite3` na primeira execução.
