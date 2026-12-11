from __future__ import annotations

from typing import Annotated, Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import database_service as repo
from models import Restaurantes
from schemas import RestauranteCreate, RestauranteResponse

app = FastAPI(
    title="98food API",
    description="API de restaurantes — CEUB (SQLAlchemy ORM)",
)


def modelo_para_resposta(restaurante: Restaurantes) -> RestauranteResponse:
    return RestauranteResponse(
        id=restaurante.id,
        nome=restaurante.nome,
        localizacao=restaurante.local,
        tipo=restaurante.categoria_id,
    )


SessaoBD = Annotated[Session, Depends(repo.obter_banco_de_dados)]


@app.get("/restaurantes", response_model=list[RestauranteResponse])
def listar_restaurantes(
    db: SessaoBD,
    nome: Annotated[Optional[str], Query(min_length=1)] = None,
) -> list[RestauranteResponse]:
    if nome is not None:
        restaurante = repo.obter_restaurante(db, 0, nome=nome.strip())
        if restaurante is None:
            return []
        return [modelo_para_resposta(restaurante)]
    return [modelo_para_resposta(r) for r in repo.obter_restaurantes(db)]


@app.post("/restaurantes", response_model=RestauranteResponse, status_code=201)
def criar_restaurante(
    restaurante: RestauranteCreate,
    db: SessaoBD,
) -> RestauranteResponse:
    dados = {
        "nome": restaurante.nome.strip(),
        "local": restaurante.localizacao.strip(),
        "tipo": restaurante.tipo,
    }
    try:
        criado = repo.inserir_restaurante(db, dados)
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Categoria (tipo) inválida ou dados inconsistentes.",
        ) from None
    return modelo_para_resposta(criado)


@app.get("/restaurantes/{restaurante_id}", response_model=RestauranteResponse)
def buscar_restaurante(
    restaurante_id: int,
    db: SessaoBD,
    nome: Annotated[Optional[str], Query(min_length=1)] = None,
) -> RestauranteResponse:
    restaurante = repo.obter_restaurante(
        db,
        restaurante_id,
        nome=nome.strip() if nome is not None else None,
    )
    if restaurante is None:
        raise HTTPException(status_code=404, detail="Restaurante não encontrado")
    return modelo_para_resposta(restaurante)


app.mount("/static", StaticFiles(directory="static"), name="static")