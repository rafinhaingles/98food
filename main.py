from __future__ import annotations

import sqlite3
from collections.abc import Generator
from typing import Annotated, Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.staticfiles import StaticFiles

import bd
from schemas import RestauranteCreate, RestauranteResponse

app = FastAPI(
    title="98food API",
    description="API de restaurantes — CEUB (SQLite)",
)


def linha_para_resposta(linha: dict) -> RestauranteResponse:
    return RestauranteResponse(
        id=linha["id"],
        nome=linha["nome"],
        localizacao=linha["local"],
        tipo=linha["tipo"],
    )


def obter_conexao_bd() -> Generator[sqlite3.Connection, None, None]:
    con = bd.obter_conexao()
    try:
        yield con
    finally:
        con.close()


ConexaoBD = Annotated[sqlite3.Connection, Depends(obter_conexao_bd)]


@app.get("/restaurantes", response_model=list[RestauranteResponse])
def listar_restaurantes(
    con: ConexaoBD,
    nome: Annotated[Optional[str], Query(min_length=1)] = None,
) -> list[RestauranteResponse]:
    if nome is not None:
        restaurante = bd.obter_restaurante(con, 0, nome=nome.strip())
        if restaurante is None:
            return []
        return [linha_para_resposta(restaurante)]
    return [linha_para_resposta(linha) for linha in bd.obter_restaurantes(con)]


@app.post("/restaurantes", response_model=RestauranteResponse, status_code=201)
def criar_restaurante(
    restaurante: RestauranteCreate,
    con: ConexaoBD,
) -> RestauranteResponse:
    dados = {
        "nome": restaurante.nome.strip(),
        "local": restaurante.localizacao.strip(),
        "tipo": restaurante.tipo,
    }
    try:
        novo_id = bd.inserir_restaurante(con, dados)
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Categoria (tipo) inválida ou dados inconsistentes.",
        ) from None
    criado = bd.obter_restaurante(con, novo_id)
    if criado is None:
        raise HTTPException(status_code=500, detail="Erro ao recuperar restaurante criado.")
    return linha_para_resposta(criado)


@app.get("/restaurantes/{restaurante_id}", response_model=RestauranteResponse)
def buscar_restaurante(
    restaurante_id: int,
    con: ConexaoBD,
    nome: Annotated[Optional[str], Query(min_length=1)] = None,
) -> RestauranteResponse:
    restaurante = bd.obter_restaurante(
        con,
        restaurante_id,
        nome=nome.strip() if nome is not None else None,
    )
    if restaurante is None:
        raise HTTPException(status_code=404, detail="Restaurante não encontrado")
    return linha_para_resposta(restaurante)


app.mount("/static", StaticFiles(directory="static"), name="static")