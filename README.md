# Gerenciador de Produtos API

Sistema para gerenciar produtos, com API REST em FastAPI, persistência em banco de dados SQLite e interface web em HTML, CSS e JavaScript que consome a própria API. Cada produto tem código, nome, quantidade e valor.

A API faz o CRUD completo de produtos (consultar, cadastrar, alterar e excluir) salvando os dados no SQLite, por meio da classe `ProdutoRepositorio`, que executa os comandos SQL de inserção, consulta, atualização e exclusão. As rotas da API têm tratamento de erros com códigos de status HTTP adequados e testes automatizados com pytest.

O repositório também mantém o menu de console da versão anterior (`index.py`, com a classe base `AbstracCrud` e o arquivo `db/produtos.json`), que ainda não foi migrado para o SQLite. A forma atual de usar o projeto é pela interface web ou direto pela API.

## Funcionalidades

### Interface web

A pasta `frontend/` tem a telinha do sistema, feita com HTML, CSS e JavaScript puro (sem framework). Ela consome a API com `fetch` e permite:

- Cadastrar um produto pelo formulário (código, nome, quantidade e valor)
- Ver a lista de produtos cadastrados em uma tabela, carregada da API ao abrir a página
- Editar um produto: o botão **Editar** preenche o formulário com os dados dele e o envio atualiza pela API
- Excluir um produto pelo botão **Excluir**
- Ver o aviso de erro retornado pela API (por exemplo, código duplicado ou produto não encontrado) e as mensagens de sucesso

Para a telinha conseguir chamar a API rodando em outra porta, a API libera o acesso do navegador com CORS (`CORSMiddleware` do FastAPI) para as origens `http://127.0.0.1:5500` e `http://localhost:5500`.

### API REST

| Método | Rota | O que faz |
| --- | --- | --- |
| `GET` | `/` | Retorna a mensagem `"Minha primeira API REST!"` |
| `GET` | `/produtos` | Lista os produtos cadastrados no banco |
| `POST` | `/produtos` | Cadastra um novo produto a partir de um JSON |
| `PUT` | `/produtos/{codigo}` | Altera nome, quantidade e valor do produto com esse código |
| `DELETE` | `/produtos/{codigo}` | Exclui o produto com esse código |

### Tratamento de erros e códigos de status

| Situação | Status | Resposta |
| --- | --- | --- |
| Produto cadastrado com sucesso (`POST`) | `201` | `"Produto cadastrado com sucesso!"` |
| Código já cadastrado (`POST`) | `409` | `"Já existe um produto com esse código."` |
| Produto não encontrado (`PUT`/`DELETE`) | `404` | `"Produto não encontrado."` |
| Produto alterado ou excluído com sucesso | `200` | Mensagem de sucesso |

Os erros são retornados com `HTTPException` do FastAPI, no campo `detail`.

### Banco de dados (SQLite)

- O banco fica no arquivo `db/produtos.db`, criado automaticamente ao rodar o projeto (o arquivo `.db` não é versionado no Git).
- A conexão e a criação da tabela ficam em `database/conexao.py`, com `CREATE TABLE IF NOT EXISTS`.
- Tabela `produtos`, com as colunas `codigo` (TEXT, chave primária), `nome` (TEXT), `quantidade` (INTEGER) e `valor` (REAL).
- As operações de banco ficam em `repositorios/ProdutoRepositorio.py`: `inserir` (INSERT), `listar_todos` (SELECT), `alterar` (UPDATE) e `excluir` (DELETE), com parâmetros nos comandos SQL.

## Tecnologias

- Python 3.10 ou superior (usa `match/case` no menu de console)
- SQLite, pelo módulo `sqlite3` da biblioteca padrão do Python
- FastAPI e Uvicorn para a API REST
- Pydantic para validar os dados recebidos pela API
- pytest e o `TestClient` do FastAPI para os testes automatizados
- HTML, CSS e JavaScript puro na interface web (`frontend/`), consumindo a API com `fetch`

## Estrutura

```text
api.py                   # API REST com FastAPI
index.py                 # Menu de console da versão anterior (JSON)
teste_banco.py           # Script de teste das operações do repositório
classes/
  Produto.py             # Classe Produto (codigo, nome, quantidade, valor)
  AbstracCrud.py         # CRUD em JSON da versão anterior
database/
  conexao.py             # Conexão com o SQLite e criação da tabela produtos
  conexao_teste.py       # Banco SQLite em memória usado nos testes
repositorios/
  ProdutoRepositorio.py  # INSERT, SELECT, UPDATE e DELETE no SQLite
tests/
  test_api.py            # Testes automatizados das rotas com pytest
frontend/
  index.html             # Página da interface web (formulário e tabela)
  style.css              # Estilos da interface web
  script.js              # JavaScript que consome a API com fetch
db/
  produtos.db            # Banco SQLite (criado ao rodar, fora do Git)
  produtos.json          # Dados da versão anterior em JSON
```

## Como rodar a API

Instale as dependências:

```bash
pip install fastapi uvicorn
```

Na pasta do projeto, inicie o servidor:

```bash
uvicorn api:app --reload
```

Depois, acesse a documentação interativa da API no navegador:

```text
http://127.0.0.1:8000/docs
```

Nessa página, é possível testar todas as rotas sem precisar de outro programa.

## Como rodar a interface web

Com a API rodando (passo acima), sirva a pasta `frontend/` na porta 5500, que é a origem liberada no CORS da API. Por exemplo, com o Python:

```bash
python -m http.server 5500 --directory frontend
```

Depois, acesse no navegador:

```text
http://127.0.0.1:5500
```

Também funciona abrir a pasta `frontend/` com a extensão Live Server do VS Code, que usa a mesma porta 5500. A telinha chama a API em `http://127.0.0.1:8000`, então a API precisa estar rodando para listar, cadastrar, editar e excluir produtos.

### Exemplo de JSON para cadastrar um produto

Envie este JSON no corpo da requisição `POST /produtos`:

```json
{
  "codigo": "002",
  "nome": "Teclado",
  "quantidade": 15,
  "valor": 149.9
}
```

Resposta esperada:

```json
{
  "mensagem": "Produto cadastrado com sucesso!"
}
```

### Exemplo para alterar um produto

Envie um `PUT` para `/produtos/002` com o JSON abaixo no corpo da requisição:

```json
{
  "codigo": "002",
  "nome": "Teclado mecânico",
  "quantidade": 10,
  "valor": 249.9
}
```

Resposta esperada:

```json
{
  "mensagem": "Produto alterado com sucesso!"
}
```

### Exemplo para excluir um produto

Envie um `DELETE` para `/produtos/002`. Resposta esperada:

```json
{
  "mensagem": "Produto excluído com sucesso!"
}
```

## Testes automatizados

Os testes ficam em `tests/test_api.py` e usam pytest com o `TestClient` do FastAPI, que chama as rotas da API sem precisar subir o servidor. Eles rodam com um banco SQLite em memória (`database/conexao_teste.py`), trocado pelo banco real durante os testes, então não alteram os dados de `db/produtos.db`.

São 8 testes, cobrindo as rotas e os casos de erro:

- `GET /` responde 200 e a mensagem `"Minha primeira API REST!"`
- `GET /produtos` responde 200
- `POST /produtos` cadastra um produto (201) e ele aparece na listagem
- `POST /produtos` com código duplicado responde 409
- `PUT /produtos/{codigo}` altera nome, quantidade e valor do produto
- `PUT /produtos/{codigo}` com código inexistente responde 404
- `DELETE /produtos/{codigo}` exclui o produto e ele some da listagem
- `DELETE /produtos/{codigo}` com código inexistente responde 404

Para rodar, instale as dependências de teste e execute o pytest na pasta do projeto:

```bash
pip install pytest httpx
python -m pytest
```

## Testando o banco

O script `teste_banco.py` exercita o repositório direto no SQLite (alterar, excluir e listar). Na pasta do projeto:

```bash
python teste_banco.py
```
