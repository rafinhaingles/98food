from pydantic import BaseModel, Field


class RestauranteCreate(BaseModel):
    nome: str = Field(..., min_length=1, max_length=50)
    localizacao: str = Field(..., min_length=1, max_length=200)
    tipo: int = Field(default=1, ge=1, description="Id da categoria (FK CATEGORIAS)")


class RestauranteResponse(BaseModel):
    id: int
    nome: str
    localizacao: str
    tipo: int