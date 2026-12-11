# 98food — API, SQLite e interface

**Aluno:** Rafael Inglês Vieira  
**Disciplina:** Desenvolvimento de Sistemas — CEUB

API REST em FastAPI com persistência em **SQLite3** (sem ORM) e página HTML estática para cadastro via `fetch`.

## Requisitos

- Python 3.10+

## Configuração

```bash
cd 98food
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Na primeira execução, o arquivo `98food.db` e as tabelas `CATEGORIAS` e `RESTAURANTES` são criados automaticamente (`bd.py`). O arquivo de banco **não** deve ser versionado (está no `.gitignore`).

## Executar o servidor

```bash
source .venv/bin/activate
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## Banco de dados

| Tabela | Colunas principais |
|--------|-------------------|
| `CATEGORIAS` | `id`, `nome` |
| `RESTAURANTES` | `id`, `nome`, `local`, `tipo` → FK `CATEGORIAS(id)` |

A categoria padrão **Geral** (`id = 1`) é inserida automaticamente. O POST aceita `tipo` opcional (padrão `1`). O JSON do frontend usa `localizacao`, mapeado para a coluna `local`.

## Endpoints

| Método | Caminho | Descrição |
|--------|---------|-----------|
| GET | `/restaurantes` | Lista todos os restaurantes |
| GET | `/restaurantes?nome=...` | Consulta por nome exato |
| POST | `/restaurantes` | Cria restaurante (`nome`, `localizacao`, `tipo` opcional) |
| GET | `/restaurantes/{id}` | Retorna pelo `id` |
| GET | `/restaurantes/{id}?nome=...` | Consulta pelo parâmetro `nome` (ignora o `id` na busca) |

Documentação interativa: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Interface web

[http://127.0.0.1:8000/static/interface.html](http://127.0.0.1:8000/static/interface.html)

## Exemplo com curl

```bash
curl -s http://127.0.0.1:8000/restaurantes

curl -s -X POST http://127.0.0.1:8000/restaurantes \
  -H "Content-Type: application/json" \
  -d '{"nome": "Sabor Mineiro", "localizacao": "Asa Sul, Brasília"}'

curl -s "http://127.0.0.1:8000/restaurantes?nome=Sabor%20Mineiro"

curl -s http://127.0.0.1:8000/restaurantes/1
```

## Estrutura

- `main.py` — rotas FastAPI e `Depends` para conexão SQLite
- `bd.py` — conexão, DDL e consultas parametrizadas (`?`)
- `schemas.py` — modelos Pydantic
- `static/interface.html` — formulário HTML + JavaScript