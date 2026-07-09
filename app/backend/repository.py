from app.backend.database import criar_conexao
from app.backend.schema import ProdutoCriacao

conexao = criar_conexao()

def criar_tabela():
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                preco REAL NOT NULL,
                estoque INTEGER NOT NULL
            )
            """
        )
        conexao.commit()

def criar_produtos(produto: ProdutoCriacao):
    cursor = conexao.execute(
        """
        INSERT INTO produtos (nome, preco, estoque)
        VALUES (?, ?, ?)
        """,
        (produto.nome, produto.preco, produto.estoque),
    )
    conexao.commit()

    return {
        "id": cursor.lastrowid,
        "nome": produto.nome,
        "preco": produto.preco,
        "estoque": produto.estoque,
    }

def listar_produtos():
    cursor = conexao.execute(
        """
        SELECT id, nome, preco, estoque
        FROM produtos
        ORDER BY id
        """
    )
    return [dict(linha) for linha in cursor.fetchall()]

criar_tabela()
