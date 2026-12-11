from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

app = FastAPI(
    title="98food API",
    description="API de restaurantes — Aula 4 (CEUB)",
)

restaurantes_db: list[dict] = []
_proximo_id = 1


class RestauranteCreate(BaseModel):
    nome: str = Field(..., min_length=1, description="Nome do restaurante")
    localizacao: str = Field(..., min_length=1, description="Localização do restaurante")


class RestauranteResponse(BaseModel):
    id: int
    nome: str
    localizacao: str


@app.get("/restaurantes", response_model=list[RestauranteResponse])
def listar_restaurantes() -> list[dict]:
    return restaurantes_db


@app.post("/restaurantes", response_model=RestauranteResponse, status_code=201)
def criar_restaurante(restaurante: RestauranteCreate) -> dict:
    global _proximo_id
    novo = {
        "id": _proximo_id,
        "nome": restaurante.nome.strip(),
        "localizacao": restaurante.localizacao.strip(),
    }
    restaurantes_db.append(novo)
    _proximo_id += 1
    return novo


@app.get("/restaurantes/{restaurante_id}", response_model=RestauranteResponse)
def obter_restaurante(restaurante_id: int) -> dict:
    for r in restaurantes_db:
        if r["id"] == restaurante_id:
            return r
    raise HTTPException(status_code=404, detail="Restaurante não encontrado")


app.mount("/static", StaticFiles(directory="static"), name="static")