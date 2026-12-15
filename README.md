# Gerenciador de Produtos API

Sistema para gerenciar produtos, com persistência em JSON. Cada produto tem código, nome, quantidade e valor. O projeto usa uma classe base abstrata (`AbstracCrud`) com as operações de CRUD, herdada pela classe `Produto`.

O projeto pode ser usado de duas formas:

- **Console:** menu no terminal, com listar, inserir, alterar e excluir produtos.
- **API REST com FastAPI:** rotas completas de CRUD (consultar, cadastrar, alterar e excluir produtos) usando JSON.

## Funcionalidades

### Console

- Listar produtos
- Inserir produto (não permite código duplicado)
- Alterar produto por índice (quantidade e valor)
- Excluir produto por índice
- Dados salvos em `db/produtos.json`

### API REST

| Método | Rota | O que faz |
| --- | --- | --- |
| `GET` | `/` | Retorna a mensagem `"Minha primeira API REST!"` |
| `GET` | `/produtos` | Lista os produtos cadastrados |
| `POST` | `/produtos` | Cadastra um novo produto a partir de um JSON |
| `PUT` | `/produtos/{codigo}` | Altera nome, quantidade e valor do produto com esse código |
| `DELETE` | `/produtos/{codigo}` | Exclui o produto com esse código |

Se o código informado no `PUT` ou no `DELETE` não existir, a API responde `"Produto não encontrado."`.

## Tecnologias

- Python 3.10 ou superior (usa `match/case`)
- Biblioteca padrão: `json` e `abc`
- FastAPI e Uvicorn para a API REST
- Pydantic para validar os dados recebidos pela API

## Estrutura

```text
index.py                 # Menu do programa no console
api.py                   # API REST com FastAPI
classes/
  AbstracCrud.py         # Classe base com inserir, alterar, excluir e listar
  Produto.py             # Classe Produto (codigo, nome, quantidade, valor)
db/
  produtos.json          # Produtos cadastrados
```

## Como rodar o console

Na pasta do projeto:

```bash
python index.py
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

## Exemplo de uso no console

```text
1 - Listar Produtos
2 - Inserir Produto
3 - Alterar Produto
4 - Excluir Produto
0 - Sair

Digite a opção desejada: 2
Digite o código do produto: 002
Digite o nome do produto: Teclado
Digite a quantidade do produto: 15
Digite o valor do produto: 149.9
Operação realizada com sucesso!
```
