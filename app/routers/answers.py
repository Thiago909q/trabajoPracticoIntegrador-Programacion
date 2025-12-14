from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.answer import Answer
from app.models.question import Question
from app.models.quiz_session import QuizSession
from app.schemas.answer import AnswerCreate, AnswerOut

router = APIRouter(
    prefix="/answers",
    tags=["Respuestas"]
)

@router.get("/session/{session_id}", summary="Listar respuestas por sesión", description="Obtiene todas las respuestas asociadas a una sesión específica")
def answers_by_session(session_id: int, db: Session = Depends(get_db)):
    return db.query(Answer).filter(Answer.quiz_session_id == session_id).all()

@router.get("/{answer_id}", summary="Obtener respuesta por ID", description="Obtiene el detalle completo de una respuesta")
def get_answer(answer_id: int, db: Session = Depends(get_db)):
    answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if not answer:
        raise HTTPException(status_code=404, detail="Respuesta no encontrada")
    return answer

@router.post("/", response_model=AnswerOut, summary="Registrar respuesta", description="Registra la respuesta de un usuario a una pregunta del quiz")
def create_answer(data: AnswerCreate, db: Session = Depends(get_db)):
    session = db.query(QuizSession).filter(QuizSession.id == data.quiz_session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Sesión inexistente")

    question = db.query(Question).filter(Question.id == data.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Pregunta inexistente")

    if data.respuesta_seleccionada >= len(question.opciones):
        raise HTTPException(status_code=400, detail="Respuesta fuera de rango")

    existing = db.query(Answer).filter(
        Answer.quiz_session_id == data.quiz_session_id,
        Answer.question_id == data.question_id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Respuesta duplicada")

    correcta = data.respuesta_seleccionada == question.respuesta_correcta

    answer = Answer(
        quiz_session_id=data.quiz_session_id,
        question_id=data.question_id,
        respuesta_seleccionada=data.respuesta_seleccionada,
        es_correcta=correcta,
        tiempo_respuesta_segundos=data.tiempo_respuesta_segundos
    )

    db.add(answer)
    db.commit()
    db.refresh(answer)
    return answer

@router.put("/{answer_id}", summary="Actualizar respuesta", description="Permite corregir una respuesta registrada previamente")
def update_answer(answer_id: int, data: AnswerCreate, db: Session = Depends(get_db)):
    answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if not answer:
        raise HTTPException(status_code=404, detail="Respuesta no encontrada")

    question = db.query(Question).filter(Question.id == data.question_id).first()
    correcta = data.respuesta_seleccionada == question.respuesta_correcta

    answer.respuesta_seleccionada = data.respuesta_seleccionada
    answer.es_correcta = correcta
    answer.tiempo_respuesta_segundos = data.tiempo_respuesta_segundos

    db.commit()
    db.refresh(answer)
    return answer
