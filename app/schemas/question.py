from pydantic import BaseModel
from typing import List, Optional

class QuestionCreate(BaseModel):
    pregunta: str
    opciones: List[str]
    respuesta_correcta: int
    explicacion: Optional[str]
    categoria: str
    dificultad: str

class QuestionOut(QuestionCreate):
    id: int
    is_active: bool

    class Config:
        from_attributes = True
