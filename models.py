from __future__ import annotations

from typing import List

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, declarative_base, mapped_column, relationship

Base = declarative_base()


class Categoria(Base):
    __tablename__ = "CATEGORIAS"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(50))

    restaurantes: Mapped[List["Restaurantes"]] = relationship(
        back_populates="categoria",
    )


class Restaurantes(Base):
    __tablename__ = "RESTAURANTES"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(50))
    local: Mapped[str] = mapped_column(String(200))
    categoria_id: Mapped[int] = mapped_column(
        "tipo",
        ForeignKey("CATEGORIAS.id"),
    )

    categoria: Mapped["Categoria"] = relationship(
        back_populates="restaurantes",
    )