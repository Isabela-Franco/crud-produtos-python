class ProdutoRepositorio:

    def __init__(self, conexao):
        self.conexao = conexao

    def inserir(self, produto):
        cursor = self.conexao.cursor()

        cursor.execute("""
            INSERT INTO produtos (codigo, nome, quantidade, valor)
            VALUES (%s, %s, %s, %s)
        """, (produto.codigo, produto.nome, produto.quantidade, produto.valor))

        self.conexao.commit()

    def listar_todos(self):
        with self.conexao.cursor() as cursor:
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
    
    def alterar(self, produto):
        cursor = self.conexao.cursor()

        cursor.execute("""
            UPDATE produtos
            SET nome = %s, quantidade = %s, valor = %s
            WHERE codigo = %s
        """, (produto.nome, produto.quantidade, produto.valor, produto.codigo))

        self.conexao.commit()
        return cursor.rowcount > 0

    def excluir(self, codigo):
        cursor = self.conexao.cursor()

        cursor.execute("DELETE FROM produtos WHERE codigo = %s", (codigo,))

        self.conexao.commit()

        return cursor.rowcount > 0