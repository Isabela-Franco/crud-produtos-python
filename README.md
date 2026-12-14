# CRUD de Produtos em Python

Sistema de console para gerenciar produtos, com persistência em JSON. Cada produto tem código, nome, quantidade e valor. O projeto usa uma classe base abstrata (`AbstracCrud`) com as operações de CRUD, herdada pela classe `Produto`.

## Funcionalidades

- Listar produtos
- Inserir produto (não permite código duplicado)
- Alterar produto por índice (quantidade e valor)
- Excluir produto por índice
- Dados salvos em `db/produtos.json`

## Tecnologias

- Python 3.10 ou superior (usa `match/case`)
- Biblioteca padrão: `json` e `abc`
- Sem dependências externas

## Estrutura

```text
index.py                 # Menu do programa (ponto de entrada)
classes/
  AbstracCrud.py         # Classe base com inserir, alterar, excluir e listar
  Produto.py             # Classe Produto (codigo, nome, quantidade, valor)
db/
  produtos.json          # Produtos cadastrados
```

## Como rodar

Na pasta do projeto:

```bash
python index.py
```

## Exemplo de uso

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
