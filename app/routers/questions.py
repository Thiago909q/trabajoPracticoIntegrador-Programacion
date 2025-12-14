from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.question import Question
from app.schemas.question import QuestionCreate, QuestionOut
import random

router = APIRouter(
    prefix="/questions",
    tags=["Preguntas"]
)

@router.get("/", summary="Listar preguntas", description="Obtiene un listado de preguntas activas con filtros por categoría, dificultad y paginación")
def list_questions(
    db: Session = Depends(get_db),
    categoria: str = None,
    dificultad: str = None,
    skip: int = 0,
    limit: int = 10
):
    query = db.query(Question).filter(Question.is_active == True)
    if categoria:
        query = query.filter(Question.categoria == categoria)
    if dificultad:
        query = query.filter(Question.dificultad == dificultad)
    return query.offset(skip).limit(limit).all()

@router.get("/random", summary="Obtener preguntas aleatorias", description="Devuelve preguntas aleatorias activas para un quiz")
def random_questions(limit: int = 5, db: Session = Depends(get_db)):
    questions = db.query(Question).filter(Question.is_active == True).all()
    return random.sample(questions, min(limit, len(questions)))

@router.get("/{question_id}", summary="Obtener pregunta por ID", description="Obtiene el detalle completo de una pregunta específica")
def get_question(question_id: int, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")
    return question

@router.post("/", response_model=QuestionOut, summary="Crear pregunta", description="Crea una nueva pregunta en el sistema")
def create_question(data: QuestionCreate, db: Session = Depends(get_db)):
    if not 3 <= len(data.opciones) <= 5:
        raise HTTPException(status_code=400, detail="Cantidad de opciones inválida")
    if data.respuesta_correcta >= len(data.opciones):
        raise HTTPException(status_code=400, detail="Respuesta fuera de rango")

    question = Question(**data.dict())
    db.add(question)
    db.commit()
    db.refresh(question)
    return question

@router.post("/bulk", summary="Carga masiva de preguntas", description="Permite crear múltiples preguntas a partir de un listado JSON")
def bulk_create(questions: list[QuestionCreate], db: Session = Depends(get_db)):
    objs = [Question(**q.dict()) for q in questions]
    db.add_all(objs)
    db.commit()
    return {"insertadas": len(objs)}

@router.put("/{question_id}", summary="Actualizar pregunta", description="Actualiza los datos de una pregunta existente")
def update_question(question_id: int, data: QuestionCreate, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")

    for k, v in data.dict().items():
        setattr(question, k, v)

    db.commit()
    db.refresh(question)
    return question

@router.delete("/{question_id}", summary="Eliminar pregunta", description="Realiza un borrado lógico de la pregunta")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Pregunta no encontrada")

    question.is_active = False
    db.commit()
    return {"eliminada": True}
