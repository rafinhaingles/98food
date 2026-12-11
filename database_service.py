from __future__ import annotations

from collections.abc import Generator
from pathlib import Path
from typing import Optional

from sqlalchemy import create_engine, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from models import Base, Categoria, Restaurantes

CAMINHO_BD = Path(__file__).resolve().parent / "98food.db"
SQLALCHEMY_DATABASE_URL = f"sqlite:///{CAMINHO_BD}"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def _garantir_categoria_padrao() -> None:
    with SessionLocal() as sessao:
        total = sessao.scalar(select(func.count()).select_from(Categoria)) or 0
        if total == 0:
            sessao.add(Categoria(nome="Geral"))
            sessao.commit()


_garantir_categoria_padrao()


def obter_banco_de_dados() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def obter_restaurantes(db: Session) -> list[Restaurantes]:
    return list(
        db.scalars(
            select(Restaurantes).order_by(Restaurantes.id),
        ).all(),
    )


def inserir_restaurante(db: Session, restaurante: dict) -> Restaurantes:
    novo = Restaurantes(
        nome=restaurante["nome"],
        local=restaurante["local"],
        categoria_id=restaurante["tipo"],
    )
    db.add(novo)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(novo)
    return novo


def obter_restaurante(
    db: Session,
    id_restaurante: int,
    nome: Optional[str] = None,
) -> Optional[Restaurantes]:
    if nome is not None:
        return db.scalar(select(Restaurantes).where(Restaurantes.nome == nome))
    return db.get(Restaurantes, id_restaurante)