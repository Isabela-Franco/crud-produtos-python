import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def obter_conexao():
    return psycopg.connect(DATABASE_URL)


def criar_tabela():
    conexao = obter_conexao()

    try:
        with conexao.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS produtos (
                    codigo TEXT PRIMARY KEY,
                    nome TEXT,
                    quantidade INTEGER,
                    valor DOUBLE PRECISION
                )
            """)

        conexao.commit()

    finally:
        conexao.close()


#criar_tabela()