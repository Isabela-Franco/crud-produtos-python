import pytest
from fastapi.testclient import TestClient
from api import app, obter_repositorio
from repositorios.ProdutoRepositorio import ProdutoRepositorio
from database.conexao_teste import criar_conexao_teste

@pytest.fixture
def cliente():
    conexao = criar_conexao_teste()

    repositorio = ProdutoRepositorio(conexao)
    app.dependency_overrides[obter_repositorio] = lambda: repositorio

    cliente_test = TestClient(app)
    yield cliente_test

    app .dependency_overrides.clear()
    conexao.close() 

def test_inicio(cliente):
    resposta = cliente.get("/")
    assert resposta.status_code == 200
    assert resposta.json() == {"mensagem": "Minha primeira API REST!"}

def test_listar_produtos(cliente):
    resposta = cliente.get("/produtos")
    assert resposta.status_code == 200

def test_cadastrar_produto(cliente):
    dados = {
        "codigo": "TESTE02",
        "nome": "Mouse",
        "quantidade": 10,
        "valor": 50.0
    }

    resposta = cliente.post("/produtos", json=dados)
    assert resposta.status_code == 201

    resposta_lista = cliente.get("/produtos")
    produtos = resposta_lista.json()
    assert any(p["codigo"] == "TESTE02" for p in produtos)

def test_cadastrar_produto_duplicado(cliente):
    dados = {
        "codigo": "DUPLICADO01",
        "nome": "Mouse",
        "quantidade": 10,
        "valor": 50.0
    }

    cliente.post("/produtos", json=dados)

    resposta = cliente.post("/produtos", json=dados)

    assert resposta.status_code == 409
    assert resposta.json()["detail"] == "Já existe um produto com esse código."

def test_alterar_produto(cliente):
    dados = {
        "codigo": "ALTERAR01",
        "nome": "Mouse",
        "quantidade": 5,
        "valor": 100.0
    }

    cliente.post("/produtos", json=dados)

    dados_alterados = {
        "codigo": "ALTERAR01",
        "nome": "Teclado",
        "quantidade": 10,
        "valor": 150.0
    }

    resposta = cliente.put("/produtos/ALTERAR01", json=dados_alterados)
    assert resposta.status_code == 200

    resposta_lista = cliente.get("/produtos")
    produtos = resposta_lista.json()
    produto = next(p for p in produtos if p["codigo"] == "ALTERAR01")

    assert produto["nome"] == "Teclado"
    assert produto["quantidade"] == 10
    assert produto["valor"] == 150.0

def test_alterar_produto_inexistente(cliente):
    dados = {
        "codigo": "INEXISTENTE01",
        "nome": "Teclado",
        "quantidade": 10,
        "valor": 150.0
    }

    resposta = cliente.put("/produtos/INEXISTENTE01", json=dados)
    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Produto não encontrado."

def test_excluir_produto(cliente):
    dados = {
        "codigo": "EXCLUIR01",
        "nome": "Monitor",
        "quantidade": 3,
        "valor": 300.0
    }

    cliente.post("/produtos", json=dados)

    resposta = cliente.delete("/produtos/EXCLUIR01")
    assert resposta.status_code == 200

    resposta_lista = cliente.get("/produtos")
    produtos = resposta_lista.json()
    assert not any(p["codigo"] == "EXCLUIR01" for p in produtos)

def test_excluir_produto_inexistente(cliente):
    resposta = cliente.delete("/produtos/INEXISTENTE02")

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Produto não encontrado."