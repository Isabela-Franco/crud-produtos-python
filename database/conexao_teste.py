import sqlite3

def criar_conexao_teste():
    conexao = sqlite3.connect(':memory:', check_same_thread=False)  # Cria um banco de dados em memória para testes

    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
            codigo TEXT PRIMARY KEY,
            nome TEXT NOT NULL,
            quantidade INTEGER NOT NULL,
            valor REAL NOT NULL
        )
    """)
    conexao.commit()
    return conexao