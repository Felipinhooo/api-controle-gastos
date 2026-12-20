from flask_openapi3 import OpenAPI, Info, Tag
from flask import redirect
from flask_cors import CORS
from sqlalchemy.exc import IntegrityError
from datetime import date

from model import Session, Categoria, Despesa
from schemas import *

info = Info(title="Bolso em Dia API", version="1.0.0")
app = OpenAPI(__name__, info=info)
CORS(app)

# definindo tags
home_tag = Tag(name="Documentação", description="Seleção de documentação: Swagger, Redoc ou RapiDoc")
categoria_tag = Tag(name="Categoria", description="Adição, visualização e remoção de categorias de gastos")
despesa_tag = Tag(name="Despesa", description="Adição, visualização e remoção de despesas")
resumo_tag = Tag(name="Resumo", description="Resumo dos gastos de um mês")


@app.get('/', tags=[home_tag])
def home():
    """Redireciona para /openapi, tela que permite a escolha do estilo de documentação.
    """
    return redirect('/openapi')


@app.post('/categoria', tags=[categoria_tag],
          responses={"200": CategoriaViewSchema, "409": ErrorSchema, "400": ErrorSchema})
def add_categoria(form: CategoriaSchema):
    """Adiciona uma nova categoria à base de dados

    Retorna uma representação da categoria criada.
    """
    categoria = Categoria(nome=form.nome, limite=form.limite)
    # abrindo conexão com a base (o "with" fecha a conexão no final)
    with Session() as session:
        try:
            # adicionando a categoria
            session.add(categoria)
            # efetivando o comando de adição na tabela
            session.commit()
            return apresenta_categoria(categoria), 200

        except IntegrityError:
            # como o nome é único, o IntegrityError indica nome repetido
            return {"mensagem": "Já existe uma categoria com esse nome"}, 409

        except Exception:
            # caso de um erro fora do previsto
            return {"mensagem": "Não foi possível salvar a categoria"}, 400


@app.get('/categorias', tags=[categoria_tag],
         responses={"200": ListagemCategoriasSchema})
def get_categorias():
    """Faz a busca por todas as categorias cadastradas

    Retorna uma representação da listagem de categorias.
    """
    with Session() as session:
        categorias = session.query(Categoria).order_by(Categoria.nome).all()
        return apresenta_categorias(categorias), 200


@app.delete('/categoria', tags=[categoria_tag],
            responses={"200": CategoriaDelSchema, "404": ErrorSchema})
def del_categoria(query: CategoriaBuscaSchema):
    """Remove uma categoria a partir do id informado

    As despesas dessa categoria também são removidas.
    Retorna uma mensagem de confirmação da remoção.
    """
    with Session() as session:
        categoria = session.query(Categoria).filter(Categoria.id == query.id).first()

        if not categoria:
            return {"mensagem": "Categoria não encontrada"}, 404

        nome = categoria.nome
        # primeiro remove as despesas da categoria (chave estrangeira)...
        session.query(Despesa).filter(Despesa.categoria == query.id).delete()
        # ...depois remove a própria categoria
        session.delete(categoria)
        session.commit()
        return {"mensagem": "Categoria removida", "nome": nome}, 200


@app.post('/despesa', tags=[despesa_tag],
          responses={"200": DespesaViewSchema, "400": ErrorSchema, "404": ErrorSchema})
def add_despesa(form: DespesaSchema):
    """Adiciona uma nova despesa a uma categoria cadastrada

    Retorna uma representação da despesa criada.
    """
    # regras que a API confere antes de salvar
    if form.valor <= 0:
        return {"mensagem": "O valor precisa ser maior que zero"}, 400
    if form.data > date.today():
        return {"mensagem": "A data não pode estar no futuro"}, 400

    with Session() as session:
        # fazendo a busca pela categoria
        categoria = session.query(Categoria).filter(Categoria.id == form.categoria_id).first()

        if not categoria:
            return {"mensagem": "Categoria não encontrada"}, 404

        # criando a despesa e ligando-a à categoria
        despesa = Despesa(descricao=form.descricao, valor=form.valor, data=form.data)
        categoria.adiciona_despesa(despesa)
        session.commit()

        return apresenta_despesa(despesa, categoria), 200


@app.get('/despesas', tags=[despesa_tag],
         responses={"200": ListagemDespesasSchema, "400": ErrorSchema})
def get_despesas(query: MesBuscaSchema):
    """Faz a busca pelas despesas cadastradas

    Informando mes e ano, traz só as despesas daquele mês; sem eles, traz todas.
    Retorna a listagem de despesas, das mais recentes para as mais antigas.
    """
    if query.mes is not None and not 1 <= query.mes <= 12:
        return {"mensagem": "O mês precisa estar entre 1 e 12"}, 400

    result = []
    with Session() as session:
        categorias = session.query(Categoria).all()
        for categoria in categorias:
            for despesa in categoria.despesas:
                # se um mês foi escolhido, pula as despesas de outros meses
                if query.mes and despesa.data.month != query.mes:
                    continue
                if query.ano and despesa.data.year != query.ano:
                    continue
                result.append(apresenta_despesa(despesa, categoria))

    # ordena pela data, da mais recente para a mais antiga
    result.sort(key=lambda d: d["data"], reverse=True)
    return {"despesas": result}, 200


@app.delete('/despesa', tags=[despesa_tag],
            responses={"200": DespesaDelSchema, "404": ErrorSchema})
def del_despesa(query: DespesaBuscaSchema):
    """Remove uma despesa a partir do id informado

    Retorna uma mensagem de confirmação da remoção.
    """
    with Session() as session:
        count = session.query(Despesa).filter(Despesa.id == query.id).delete()
        session.commit()

    if count:
        return {"mensagem": "Despesa removida", "id": query.id}, 200
    else:
        return {"mensagem": "Despesa não encontrada"}, 404


@app.get('/resumo', tags=[resumo_tag],
         responses={"200": ResumoSchema, "400": ErrorSchema})
def get_resumo(query: MesBuscaSchema):
    """Calcula quanto foi gasto em cada categoria no mês escolhido

    Sem mes e ano, usa o mês atual. Compara o gasto com o limite:
    "ok" abaixo de 80%, "atenção" de 80% a 100%, "estourado" acima de 100%
    e "sem limite" quando não há limite.
    """
    if query.mes is not None and not 1 <= query.mes <= 12:
        return {"mensagem": "O mês precisa estar entre 1 e 12"}, 400

    hoje = date.today()
    # se o mês ou o ano não vierem, usa os de hoje
    mes = query.mes or hoje.month
    ano = query.ano or hoje.year

    total = 0
    resultado = []

    with Session() as session:
        categorias = session.query(Categoria).order_by(Categoria.nome).all()
        for categoria in categorias:
            # soma só as despesas do mês e do ano escolhidos
            gasto = 0
            for despesa in categoria.despesas:
                if despesa.data.month == mes and despesa.data.year == ano:
                    gasto = gasto + despesa.valor
            total = total + gasto

            # compara o gasto com o limite
            if not categoria.limite:
                percentual = None
                situacao = "sem limite"
            else:
                percentual = round(gasto / categoria.limite * 100, 1)
                if percentual > 100:
                    situacao = "estourado"
                elif percentual >= 80:
                    situacao = "atenção"
                else:
                    situacao = "ok"

            resultado.append({
                "nome": categoria.nome,
                "gasto": round(gasto, 2),
                "limite": categoria.limite,
                "percentual": percentual,
                "situacao": situacao,
            })

    return {"mes": mes, "ano": ano, "total": round(total, 2), "categorias": resultado}, 200
