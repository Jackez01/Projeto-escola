# Arquivo que faz as validações dos dados

from pydantic import BaseModel

#definimos o que vem da requisição
class EstudanteBase(BaseModel):
    nome: str
    idade: int

class EstudanteCreate(EstudanteBase):
    pass


# Resposta do estudante
class EstudanteResponse(EstudanteBase):
    id: int
    class Config:
        # stá falando pro pydantic que podemos ler o campo do estudante direto do modelo
        from_attributes = True

class matriculaBase(BaseModel):
    estudante_id: int
    nome_disciplina: str

class MatriculaCreate(matriculaBase):
    pass

class MatriculaResponse(matriculaBase):
    id: int
    # para dizer que o pydanticpegue diretamente do modelo criado
    class Config:
        from_attributes = True