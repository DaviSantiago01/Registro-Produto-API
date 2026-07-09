import sqlite3


NOME_BANCO = "produtos.db"


def criar_conexao():
    """Cria a conexao SQLite usada pela aplicacao."""
    conexao = sqlite3.connect(NOME_BANCO, check_same_thread=False)
    conexao.row_factory = sqlite3.Row
    return conexao
