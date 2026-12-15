from fastapi import FastAPI
from classes.Produto import Produto
from pydantic import BaseModel

app = FastAPI()

class ProdutoRequest(BaseModel):
    codigo: str
    nome: str
    quantidade: int
    valor: float

@app.get("/")
def inicio():
    return {"mensagem": "Minha primeira API REST!"}

@app.get("/produtos")
def listar_produtos():
    return Produto.consultar()

@app.post("/produtos")
def cadastrar_produto(produto: ProdutoRequest):
    novo_produto = Produto(
        codigo=produto.codigo,
        nome=produto.nome,
        quantidade=produto.quantidade,
        valor=produto.valor
    )
    novo_produto.inserir()
    return {"mensagem": "Produto cadastrado com sucesso!"}
