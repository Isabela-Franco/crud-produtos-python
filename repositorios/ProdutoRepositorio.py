from database.conexao import conexao

class ProdutoRepositorio:

    @staticmethod
    def inserir(produto):
        cursor = conexao.cursor()

        cursor.execute("""
            INSERT INTO produtos (codigo, nome, quantidade, valor)
            VALUES (?, ?, ?, ?)
        """, (produto.codigo, produto.nome, produto.quantidade, produto.valor))

        conexao.commit()

    @staticmethod
    def listar_todos():
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM produtos")
        produtos = cursor.fetchall()

        return [
            {
                "codigo": produto[0],
                "nome": produto[1],
                "quantidade": produto[2],
                "valor": produto[3]
            }
            for produto in produtos
        ]

    @staticmethod
    def alterar(produto):
        cursor = conexao.cursor()

        cursor.execute("""
            UPDATE produtos
            SET nome = ?, quantidade = ?, valor = ?
            WHERE codigo = ?
        """, (produto.nome, produto.quantidade, produto.valor, produto.codigo))

        conexao.commit()
        return cursor.rowcount > 0

    @staticmethod
    def excluir(codigo):
        cursor = conexao.cursor()

        cursor.execute("DELETE FROM produtos WHERE codigo = ?", (codigo,))

        conexao.commit()

        return cursor.rowcount > 0