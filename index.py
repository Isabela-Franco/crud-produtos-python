from classes.Produto import Produto

def menu():
    print()
    print("1 - Listar Produtos")
    print("2 - Inserir Produto")
    print("3 - Alterar Produto")
    print("4 - Excluir Produto")
    print("0 - Sair")
    print()

opcao = 1

while opcao != 0:

    menu()
    opcao = int(input("Digite a opção desejada: "))

    match opcao:
        case 1:
            print()
            print('**************************************************************************')
            Produto.listarTodos()
            print('**************************************************************************')

        case 2:
            codigo = input("Digite o código do produto: ")
            nome = input("Digite o nome do produto: ")
            quantidade = int(input("Digite a quantidade do produto: "))
            valor = float(input("Digite o valor do produto: "))

            produto = Produto(codigo, nome, quantidade, valor)
            produto.inserir()

        case 3:
            Produto.listarTodos()
            codigo = input("Digite o código do produto que deseja alterar: ")
            lista = Produto.consultar()
            item = next((p for p in lista if p['codigo'] == codigo), None)

            if item is None:
                print("Item não encontrado.")
            else:
                quantidade = int(input("Digite a nova quantidade do produto: "))
                valor = float(input("Digite o novo valor? "))

                produto = Produto(item['codigo'], item['nome'], quantidade, valor)
                produto.alterar(codigo)

        case 4:
            Produto.listarTodos()
            selecionado = input("Digite o código do produto que deseja excluir: ")

            Produto.excluir(selecionado)

print()
print('Programa finalizado!')