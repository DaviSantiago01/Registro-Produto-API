# Registro Produto API

API simples para cadastro e consulta de produtos, com validação de dados, registro de eventos em log e persistência local com SQLite.

## Visão geral

O projeto foi construído com FastAPI para expor um fluxo básico de cadastro de produtos.
Ele foi desenvolvido para praticar conceitos de observabilidade, logging e rastreamento de eventos em uma aplicação backend simples.
Cada operação relevante gera logs em arquivo e no terminal, o que ajuda a acompanhar cenários de sucesso, aviso e erro durante a execução da aplicação.

## Recursos

- Cadastro de produtos
- Listagem de produtos
- Persistência local com SQLite
- Logs em arquivo e no terminal
- Validação de dados antes da gravação

## Estrutura

```text
app/
  __init__.py
  main.py
  logger_config.py
  database.py
  schema.py
  repository.py
  requests_test.py
```

## Execução

Na raiz do projeto:

```bash
python -m uvicorn app.main:app --reload
```

Documentação interativa:

```text
http://127.0.0.1:8000/docs
```

## Teste rápido

Para disparar requisições automáticas sem abrir Postman:

```bash
python -m app.requests_test
```

## Endpoints

### Criar produto

`POST /produtos`

Exemplo de corpo:

```json
{
  "nome": "Caderno",
  "preco": 19.9,
  "estoque": 10
}
```

### Listar produtos

`GET /produtos`

## Persistência e logs

- Os dados são salvos em `produtos.db`
- Os logs são gravados em `app.log`

Exemplos de mensagens:

- `Criando produto: Caderno`
- `Produto rejeitado: o preço deve ser maior que zero.`
- `Listando produtos`
