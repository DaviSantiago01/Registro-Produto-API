from fastapi.testclient import TestClient

from app.backend.main import app


cliente = TestClient(app)


def executar_requisicoes():
    requisicoes = [
        {
            "titulo": "Produto válido",
            "metodo": "post",
            "caminho": "/produtos",
            "json": {"nome": "Caderno", "preco": 19.9, "estoque": 10},
        },
        {
            "titulo": "Estoque zerado",
            "metodo": "post",
            "caminho": "/produtos",
            "json": {"nome": "Caneta", "preco": 4.5, "estoque": 0},
        },
        {
            "titulo": "Preço inválido",
            "metodo": "post",
            "caminho": "/produtos",
            "json": {"nome": "Mochila", "preco": -1, "estoque": 5},
        },
        {
            "titulo": "Nome vazio",
            "metodo": "post",
            "caminho": "/produtos",
            "json": {"nome": "", "preco": 10, "estoque": 3},
        },
        {
            "titulo": "Listar produtos",
            "metodo": "get",
            "caminho": "/produtos",
        },
    ]

    for requisicao in requisicoes:
        print(f"\n--- {requisicao['titulo']} ---")

        if requisicao["metodo"] == "post":
            resposta = cliente.post(requisicao["caminho"], json=requisicao["json"])
        else:
            resposta = cliente.get(requisicao["caminho"])

        print("Status:", resposta.status_code)
        print("Resposta:", resposta.json())


if __name__ == "__main__":
    executar_requisicoes()
