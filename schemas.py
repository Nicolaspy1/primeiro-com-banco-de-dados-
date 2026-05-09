from pydantic import BaseModel
from typing import List, Optional 

class MarcaBase(BaseModel):
    marca: str
    pais: str

class MarcaCreate(MarcaBase):
    pass

class Marca(MarcaBase):
    id: int
    
    class Config:
        from_attributes = True


class ModeloBase(BaseModel):
    modelo: str
    ano: int
    preco: float
    id_marcas: int


class ModeloCreate(ModeloBase):
    pass

class Modelo(ModeloBase):
    id: int
    marca_criadora: Optional[Marca] = None
    
    class Config:
        from_attributes=True