from fastapi import FastAPI, HTTPException
from app.backend.logger_config import configurar_logger
from app.backend.repository import criar_produtos, listar_produtos
from app.backend.schema import ProdutoCriacao


app = FastAPI()
logger = configurar_logger()


@app.post("/produtos")
def criar_produto(produto: ProdutoCriacao):
    # Essas validacoes existem para disparar logs diferentes durante os testes.
    if not produto.nome.strip():
        logger.error("Produto rejeitado: o nome não pode estar vazio.")
        raise HTTPException(status_code=400, detail="O nome não pode estar vazio.")

    if produto.preco <= 0:
        logger.error("Produto rejeitado: o preço deve ser maior que zero.")
        raise HTTPException(status_code=400, detail="O preço deve ser maior que zero.")

    if produto.estoque < 0:
        logger.error("Produto rejeitado: o estoque não pode ser negativo.")
        raise HTTPException(status_code=400, detail="O estoque não pode ser negativo.")

    if produto.estoque == 0:
        logger.warning("Produto cadastrado com estoque zerado: %s", produto.nome)
    elif produto.estoque <= 2:
        logger.warning("Estoque baixo para o produto: %s", produto.nome)

    logger.info("Criando produto: %s", produto.nome)
    return criar_produtos(produto)


@app.get("/produtos")
def listar_produtos():
    logger.info("Listando produtos")
    return listar_produtos()
