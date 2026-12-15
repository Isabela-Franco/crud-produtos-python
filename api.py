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
        codigo = produto.codigo,
        nome = produto.nome,
        quantidade = produto.quantidade,
        valor = produto.valor
    )
    novo_produto.inserir()
    return {"mensagem": "Produto cadastrado com sucesso!"}

@app.put("/produtos/{codigo}")
def alterar_produto(codigo: str, produto: ProdutoRequest):
    lista = Produto.consultar()
    item = next((p for p in lista if p['codigo'] == codigo), None)
    if item is None:
        return {"mensagem": "Produto não encontrado."}

    novo_produto = Produto(
        codigo = item['codigo'],
        nome = produto.nome,
        quantidade = produto.quantidade,
        valor = produto.valor
    )
    novo_produto.alterar(codigo)
    return {"mensagem": "Produto alterado com sucesso!"}

@app.delete("/produtos/{codigo}")
def excluir_produto(codigo: str):
    resultado = Produto.excluir(codigo)
    print('Resultado:', resultado)
    if resultado:
        return {"mensagem": "Produto excluído com sucesso!"}
    else:
        return {"mensagem": "Produto não encontrado."}