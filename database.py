from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# O caminho para o arquivo que já aparece na sua foto
SQLALCHEMY_DATABASE_URL = "sqlite:///./garagem.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal() # Cria a sessão (a conversa com o banco)
    try:
        yield db        # Entrega a sessão para a rota que pediu
    finally:
        db.close()      # Quando a rota termina, ele fecha a sessão sozinho