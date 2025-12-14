from typing import Optional
from pydantic import BaseModel

class AnswerCreate(BaseModel):
    quiz_session_id: int
    question_id: int
    respuesta_seleccionada: int
    tiempo_respuesta_segundos: Optional[int] = None

class AnswerOut(BaseModel):
    id: int
    es_correcta: bool

    class Config:
        from_attributes = True
