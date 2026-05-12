from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

# Criar classe estudante e herdar a Base
class Estudante(Base):
    __tablename__ = 'estudantes'
    #Coluna chamada id do tipo Integer
    id = Column(Integer, primary_key=True, index=True)
    # tipo string do tamanho 100 e não pode aceitar campos nulos
    nome = Column(String(100), nullable=False)
    idade = Column(Integer)

class Matricula(Base):
    __tablename__ = 'matriculas'
    id = Column(Integer, primary_key=True, index=True)
    estudante_id = Column(Integer, ForeignKey('estudante.id'))
    nome_disciplina = Column(String(100), nullable=False)