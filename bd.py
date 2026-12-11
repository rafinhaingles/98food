from __future__ import annotations

import sqlite3
from pathlib import Path

CAMINHO_BD = Path(__file__).resolve().parent / "98food.db"


def obter_conexao() -> sqlite3.Connection:
    con = sqlite3.connect(CAMINHO_BD, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def inicializar_bd(con: sqlite3.Connection) -> None:
    cur = con.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS CATEGORIAS (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(50)
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS RESTAURANTES (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome VARCHAR(50),
            local VARCHAR(200),
            tipo INTEGER,
            FOREIGN KEY (tipo) REFERENCES CATEGORIAS(id)
        )
        """
    )
    cur.execute("SELECT COUNT(*) AS total FROM CATEGORIAS")
    if cur.fetchone()["total"] == 0:
        cur.execute("INSERT INTO CATEGORIAS (nome) VALUES (?)", ("Geral",))
    con.commit()


def obter_restaurantes(con: sqlite3.Connection) -> list[dict]:
    cur = con.cursor()
    cur.execute("SELECT id, nome, local, tipo FROM RESTAURANTES ORDER BY id")
    return [dict(linha) for linha in cur.fetchall()]


def inserir_restaurante(con: sqlite3.Connection, restaurante: dict) -> int:
    cur = con.cursor()
    cur.execute(
        "INSERT INTO RESTAURANTES (nome, local, tipo) VALUES (?, ?, ?)",
        (restaurante["nome"], restaurante["local"], restaurante["tipo"]),
    )
    con.commit()
    return int(cur.lastrowid)


def obter_restaurante(
    con: sqlite3.Connection,
    id_restaurante: int,
    nome: str | None = None,
) -> dict | None:
    cur = con.cursor()
    if nome is not None:
        cur.execute(
            "SELECT id, nome, local, tipo FROM RESTAURANTES WHERE nome = ?",
            (nome,),
        )
    else:
        cur.execute(
            "SELECT id, nome, local, tipo FROM RESTAURANTES WHERE id = ?",
            (id_restaurante,),
        )
    linha = cur.fetchone()
    if linha is None:
        return None
    return dict(linha)


# Garante que o arquivo e as tabelas existem ao importar o módulo.
with obter_conexao() as _con:
    inicializar_bd(_con)