from fastapi import FastAPI
from classes.Produto import Produto
from pydantic import BaseModel, Field, field_validator
from repositorios.ProdutoRepositorio import ProdutoRepositorio
import psycopg
from database.conexao import obter_conexao
from fastapi import Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://gerenciador-de-produtos-api-1-cis5.onrender.com"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

def obter_repositorio():
    conexao = obter_conexao()

    try:
        yield ProdutoRepositorio(conexao)
        
    finally:
        conexao.close()

@app.get("/teste-banco")
def teste_banco():
    conexao = obter_conexao()

    try:
        with conexao.cursor() as cursor:
            cursor.execute("SELECT 1")
            resultado = cursor.fetchone()

        return {"conexao": resultado[0]}

    finally:
        conexao.close()

class ProdutoRequest(BaseModel):
    codigo: str = Field(min_length=1)
    nome: str
    quantidade: int
    valor: float

    @field_validator("codigo")
    @classmethod
    def validar_codigo(cls, valor):
        valor = valor.strip()

        if not valor:
            raise ValueError("O código é obrigatorio.")
        return valor

@app.get("/")
def inicio():
    return {"mensagem": "Minha primeira API REST!"}

@app.get("/produtos")
def listar_produtos(repositorio: ProdutoRepositorio = Depends(obter_repositorio)):
    return repositorio.listar_todos()

@app.post("/produtos", status_code=201)
def cadastrar_produto(
    produto: ProdutoRequest,
    repositorio: ProdutoRepositorio = Depends(obter_repositorio)
):
    novo_produto = Produto(
        codigo = produto.codigo,
        nome = produto.nome,
        quantidade = produto.quantidade,
        valor = produto.valor
    )

    try:
        repositorio.inserir(novo_produto)
    except psycopg.IntegrityError:
        repositorio.conexao.rollback()

        raise HTTPException(
            status_code = 409,
            detail = "Já existe um produto com esse código."
        )
    return {"mensagem": "Produto cadastrado com sucesso!"}

@app.put("/produtos/{codigo}")
def alterar_produto(
    codigo: str, 
    produto: ProdutoRequest,
    repositorio: ProdutoRepositorio = Depends(obter_repositorio)
):
    lista = repositorio.listar_todos()
    item = next((p for p in lista if p['codigo'] == codigo), None)
    if item is None:
        raise HTTPException(
            status_code = 404,
            detail = "Produto não encontrado."
        )

    novo_produto = Produto(
        codigo = item['codigo'],
        nome = produto.nome,
        quantidade = produto.quantidade,
        valor = produto.valor
    )
    repositorio.alterar(novo_produto)
    return {"mensagem": "Produto alterado com sucesso!"}

@app.delete("/produtos/{codigo}")
def excluir_produto(
    codigo: str,
    repositorio: ProdutoRepositorio = Depends(obter_repositorio)
):
    resultado = repositorio.excluir(codigo)
    
    if resultado:
        return {"mensagem": "Produto excluído com sucesso!"}
    raise HTTPException(
        status_code = 404,
        detail = "Produto não encontrado."
    )