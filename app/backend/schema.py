from pydantic import BaseModel

class ProdutoCriacao(BaseModel):
    nome: str
    preco: float
    estoque: int

class ProdutoResposta(BaseModel):
    id: int
    nome: str
    preco: float
    estoque: int
