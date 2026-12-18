# Gerenciador de Produtos API

Sistema para gerenciar produtos, com API REST em FastAPI, persistência em PostgreSQL (Neon) e interface web em HTML, CSS e JavaScript. Cada produto tem código, nome, quantidade e valor.

**Projeto publicado:** a interface web está em https://gerenciador-de-produtos-api-1-cis5.onrender.com e a API em https://gerenciador-de-produtos-api-hm5f.onrender.com (documentação interativa em https://gerenciador-de-produtos-api-hm5f.onrender.com/docs), hospedadas no Render.

A API faz o CRUD completo de produtos (consultar, cadastrar, alterar e excluir) salvando os dados no PostgreSQL, por meio da classe `ProdutoRepositorio`, que executa os comandos SQL de inserção, consulta, atualização e exclusão. As rotas da API têm tratamento de erros com códigos de status HTTP adequados. A interface web consome a API com `fetch` e permite listar, cadastrar, editar e excluir produtos pelo navegador.

O repositório também mantém o menu de console da versão anterior (`index.py`, com a classe base `AbstracCrud` e o arquivo `db/produtos.json`), que ainda não foi migrado para o PostgreSQL. A forma atual de usar o projeto é pela interface web, que consome a API, ou diretamente pelas rotas da API.

## Funcionalidades

### API REST

| Método | Rota | O que faz |
| --- | --- | --- |
| `GET` | `/` | Retorna a mensagem `"Minha primeira API REST!"` |
| `GET` | `/produtos` | Lista os produtos cadastrados no banco |
| `POST` | `/produtos` | Cadastra um novo produto a partir de um JSON |
| `PUT` | `/produtos/{codigo}` | Altera nome, quantidade e valor do produto com esse código |
| `DELETE` | `/produtos/{codigo}` | Exclui o produto com esse código |

### Interface web

A pasta `frontend/` tem a tela do sistema, em HTML, CSS e JavaScript puro:

- Formulário para cadastrar um produto (código, nome, quantidade e valor)
- Tabela com os produtos cadastrados, carregada da API com `fetch` (`GET /produtos`)
- Botão **Editar**, que preenche o formulário e salva com `PUT /produtos/{codigo}`
- Botão **Excluir**, que remove o produto com `DELETE /produtos/{codigo}`
- Mensagens de sucesso e de erro da API exibidas na tela

A API libera o acesso da interface com CORS (`CORSMiddleware`) para as origens `http://127.0.0.1:5500`, `http://localhost:5500` e a interface publicada no Render (`https://gerenciador-de-produtos-api-1-cis5.onrender.com`).

### Tratamento de erros e códigos de status

| Situação | Status | Resposta |
| --- | --- | --- |
| Produto cadastrado com sucesso (`POST`) | `201` | `"Produto cadastrado com sucesso!"` |
| Código já cadastrado (`POST`) | `409` | `"Já existe um produto com esse código."` |
| Produto não encontrado (`PUT`/`DELETE`) | `404` | `"Produto não encontrado."` |
| Produto alterado ou excluído com sucesso | `200` | Mensagem de sucesso |

Os erros são retornados com `HTTPException` do FastAPI, no campo `detail`.

### Banco de dados (PostgreSQL no Neon)

- O banco é PostgreSQL hospedado no Neon, acessado com a biblioteca `psycopg`.
- A string de conexão vem da variável de ambiente `DATABASE_URL`, lida de um arquivo `.env` local com `python-dotenv` (o `.env` não é versionado no Git) ou das variáveis de ambiente do Render em produção.
- A conexão e a criação da tabela ficam em `database/conexao.py`, com `CREATE TABLE IF NOT EXISTS`.
- Tabela `produtos`, com as colunas `codigo` (TEXT, chave primária), `nome` (TEXT), `quantidade` (INTEGER) e `valor` (DOUBLE PRECISION).
- As operações de banco ficam em `repositorios/ProdutoRepositorio.py`: `inserir` (INSERT), `listar_todos` (SELECT), `alterar` (UPDATE) e `excluir` (DELETE), com parâmetros nos comandos SQL.

## Tecnologias

- Python 3.10 ou superior (usa `match/case` no menu de console)
- PostgreSQL (Neon), pela biblioteca `psycopg`, com a conexão em variável de ambiente (`DATABASE_URL`)
- FastAPI e Uvicorn para a API REST
- Pydantic para validar os dados recebidos pela API
- pytest e o `TestClient` do FastAPI para os testes automatizados
- HTML, CSS e JavaScript (com `fetch`) na interface web

## Estrutura

```text
api.py                   # API REST com FastAPI
frontend/
  index.html             # Tela de cadastro e listagem de produtos
  script.js              # Consome a API com fetch (listar, cadastrar, editar, excluir)
  style.css              # Estilos da interface
index.py                 # Menu de console da versão anterior (JSON)
teste_banco.py           # Script de teste das operações do repositório
classes/
  Produto.py             # Classe Produto (codigo, nome, quantidade, valor)
  AbstracCrud.py         # CRUD em JSON da versão anterior
database/
  conexao.py             # Conexão com o PostgreSQL (Neon) e criação da tabela produtos
  conexao_teste.py       # Banco em memória usado nos testes (em adaptação após a migração)
repositorios/
  ProdutoRepositorio.py  # INSERT, SELECT, UPDATE e DELETE no PostgreSQL
tests/
  test_api.py            # Testes automatizados das rotas com pytest
db/
  produtos.json          # Dados da versão anterior em JSON
requirements.txt         # Dependências para rodar e hospedar (FastAPI, Uvicorn, psycopg, python-dotenv)
```

## Como rodar a API

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie um arquivo `.env` na pasta do projeto com a conexão do seu banco PostgreSQL (por exemplo, no Neon):

```text
DATABASE_URL=postgresql://usuario:senha@host/banco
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

Com a API rodando em `http://127.0.0.1:8000`, sirva a pasta `frontend/` na porta 5500 (por exemplo, com a extensão Live Server do VS Code) e acesse:

```text
http://127.0.0.1:5500
```

A interface publicada chama a API de produção no Render. Para testar tudo localmente, aponte a constante `API_URL` em `frontend/script.js` para `http://127.0.0.1:8000`.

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

Os testes ficam em `tests/test_api.py` e usam pytest com o `TestClient` do FastAPI, que chama as rotas da API sem precisar subir o servidor.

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

O script `teste_banco.py` é da versão anterior do repositório e ainda não foi adaptado para a classe `ProdutoRepositorio` atual; ele não roda como está.
