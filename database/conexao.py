import sqlite3

conexao = sqlite3.connect(
    'db/produtos.db',
    check_same_thread=False
)

cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        codigo TEXT PRIMARY KEY,
        nome TEXT,
        quantidade INTEGER,
        valor REAL
    )
""")

conexao.commit()

print("Tabela 'produtos' criada com sucesso!")