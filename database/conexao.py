import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

conexao = psycopg.connect(DATABASE_URL)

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