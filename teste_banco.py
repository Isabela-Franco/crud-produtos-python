from classes.Produto import Produto
from repositorios.ProdutoRepositorio import ProdutoRepositorio

produto = Produto('002', 'Produto Teste Alterado', 10, 99.99)
#ProdutoRepositorio.inserir(produto)

ProdutoRepositorio.alterar(produto)

resultado = ProdutoRepositorio.excluir('002')
print(resultado)

print(ProdutoRepositorio.listar_todos())
