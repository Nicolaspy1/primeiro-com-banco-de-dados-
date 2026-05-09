from database import Base
from sqlalchemy import Column, Integer, String, Float, ForeignKey 
from sqlalchemy.orm import relationship


class Marca(Base):
    __tablename__ = "marcas"

    id = Column(Integer, primary_key=True, index=True)
    nome_marca = Column(String, nullable=False)
    pais_carro= Column(String, nullable=False)

    modelos = relationship("Modelo", back_populates="marca_criadora")


class Modelo(Base):
    __tablename__ = "modelos"

    id = Column(Integer, primary_key=True, index=True)
    nome_modelo = Column(String, nullable=False)
    ano_modelo = Column(Integer, nullable=False)
    preco_modelo = Column(Float, default=0.0)


    id_marcas = Column(Integer, ForeignKey("marcas.id", ondelete="CASCADE"))

    marca_criadora = relationship("Marca", back_populates="modelos")

