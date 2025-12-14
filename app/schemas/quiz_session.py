from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class QuizSessionCreate(BaseModel):
    usuario_nombre: Optional[str]

class QuizSessionOut(BaseModel):
    id: int
    estado: str
    puntuacion_total: int
    preguntas_correctas: int
    preguntas_respondidas: int
    fecha_inicio: datetime
    fecha_fin: Optional[datetime]

    class Config:
        from_attributes = True
