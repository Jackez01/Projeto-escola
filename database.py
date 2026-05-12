from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import sessionmaker

DATABASE_URL = "postgresql://postgres:postgres@localhost/escola"

engine = create_engine(DATABASE_URL)

# Criando uma sessão:
# engine = motor do banco de dados vai comunicar o banco de dados com o FastAPI
#SessionLocal = conexão temporaria entre o banco de dados
# Base serve para criar as entidades
SessionLocal = sessionmaker(bind=engine)

# Criando a base
Base = declarative_base()