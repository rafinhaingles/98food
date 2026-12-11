# 98food — API e interface (Aula 4)

**Aluno:** Rafael Inglês Vieira  
**Disciplina:** Desenvolvimento de Sistemas — CEUB

API REST em FastAPI para cadastro de restaurantes (armazenamento em memória) e página HTML estática para envio via `fetch`.

## Requisitos

- Python 3.10+

## Configuração

```bash
cd 98food
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Executar o servidor

```bash
source .venv/bin/activate
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

## Endpoints

| Método | Caminho | Descrição |
|--------|---------|-----------|
| GET | `/restaurantes` | Lista todos os restaurantes |
| POST | `/restaurantes` | Cria restaurante (JSON: `nome`, `localizacao`) |
| GET | `/restaurantes/{id}` | Retorna um restaurante pelo id |

Documentação interativa: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Interface web

Abra no navegador:

[http://127.0.0.1:8000/static/interface.html](http://127.0.0.1:8000/static/interface.html)

## Exemplo com curl

```bash
curl -s http://127.0.0.1:8000/restaurantes

curl -s -X POST http://127.0.0.1:8000/restaurantes \
  -H "Content-Type: application/json" \
  -d '{"nome": "Sabor Mineiro", "localizacao": "Asa Sul, Brasília"}'

curl -s http://127.0.0.1:8000/restaurantes/1
```