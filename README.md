# 98food — API, SQLite (ORM) e interface

**Aluno:** Rafael Inglês Vieira  
**Disciplina:** Desenvolvimento de Sistemas — CEUB

API REST em FastAPI com persistência em **SQLite** via **SQLAlchemy 2.x** (ORM) e página HTML estática para cadastro via `fetch`.

## Requisitos

- Python 3.9+ (ambiente `.venv` do projeto)

## Configuração

```bash
cd 98food
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

O arquivo `98food.db` é reutilizado entre atividades (dados preservados). Tabelas `CATEGORIAS` e `RESTAURANTES` já existentes não são recriadas; `create_all` apenas garante o schema em bancos novos. O arquivo **não** deve ser versionado.

## Executar o servidor

```bash
source .venv/bin/activate
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## Banco de dados (ORM)

| Modelo | Tabela | Observação |
|--------|--------|------------|
| `Categoria` | `CATEGORIAS` | `id`, `nome` |
| `Restaurantes` | `RESTAURANTES` | `id`, `nome`, `local`, `categoria_id` → coluna SQLite **`tipo`** (FK) |

Relacionamento: `Categoria.restaurantes` ↔ `Restaurantes.categoria`.

O JSON da API usa `localizacao` (mapeado para `local`) e `tipo` (id da categoria). Categoria padrão **Geral** (`id = 1`) é garantida se o banco estiver vazio.

## Endpoints

| Método | Caminho | Descrição |
|--------|---------|-----------|
| GET | `/restaurantes` | Lista todos |
| GET | `/restaurantes?nome=...` | Consulta por nome exato |
| POST | `/restaurantes` | Cria (`nome`, `localizacao`, `tipo` opcional) |
| GET | `/restaurantes/{id}` | Por id (`int`; valor inválido → `422`) |
| GET | `/restaurantes/{id}?nome=...` | Consulta por `nome` |

Documentação: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Interface web

[http://127.0.0.1:8000/static/interface.html](http://127.0.0.1:8000/static/interface.html)

## Exemplo com curl

```bash
curl -s http://127.0.0.1:8000/restaurantes

curl -s -X POST http://127.0.0.1:8000/restaurantes \
  -H "Content-Type: application/json" \
  -d '{"nome": "Novo Lanche", "localizacao": "Ceilândia"}'

curl -s "http://127.0.0.1:8000/restaurantes?nome=Pizza%2098"

curl -s http://127.0.0.1:8000/restaurantes/1
```

## Estrutura

- `main.py` — rotas e `Depends(obter_banco_de_dados)`
- `models.py` — modelos ORM (`declarative_base`, `Mapped`, `relationship`)
- `database_service.py` — `engine`, `sessionmaker`, consultas ORM
- `schemas.py` — Pydantic
- `bd.py` — camada SQLite nativa (atividade anterior; referência)
- `static/interface.html` — frontend HTML + `fetch`