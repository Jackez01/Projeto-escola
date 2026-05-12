# arquivo que define os endpoints do modelo

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import SessionLocal, engine

# Cria tabelas no PostgreSQL (caso não existam)
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# criar conexão e fechar 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# rotas que vamos utilizar
@app.post('/estudantes/', response_model=schemas.EstudanteResponse)
def create_student(student: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    # criando no banco de dados um objeto do modelo estudante com as informações do navegador
    db_student = models.Estudante(**student.model_dump())
    # Adiconar essa variavel no banco de dados
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

#tipo de resposta que vai ser validado pelo pydantic vai ser um lista
@app.get('/estudantes/', response_model= List[schemas.EstudanteResponse])
def read_students(db: Session = Depends(get_db())):
    students = db.query(models.Estudante).all()
    return students