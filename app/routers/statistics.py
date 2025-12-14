from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.question import Question
from app.models.quiz_session import QuizSession
from app.models.answer import Answer

router = APIRouter(
    prefix="/statistics",
    tags=["Estadísticas"]
)

@router.get("/global", summary="Estadísticas globales", description="Obtiene estadísticas generales del sistema de quiz")
def global_stats(db: Session = Depends(get_db)):
    total_questions = db.query(Question).filter(Question.is_active == True).count()
    sessions = db.query(QuizSession).filter(QuizSession.estado == "completado").count()
    total_answers = db.query(Answer).count()
    correct = db.query(Answer).filter(Answer.es_correcta == True).count()

    promedio = (correct / total_answers) * 100 if total_answers else 0

    return {
        "preguntas_activas": total_questions,
        "sesiones_completadas": sessions,
        "promedio_aciertos": round(promedio, 2)
    }

@router.get("/session/{session_id}", summary="Estadísticas por sesión", description="Obtiene estadísticas detalladas de una sesión específica")
def session_stats(session_id: int, db: Session = Depends(get_db)):
    session = db.query(QuizSession).filter(QuizSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    answers = db.query(Answer).filter(Answer.quiz_session_id == session_id).all()
    total = len(answers)
    correct = sum(1 for a in answers if a.es_correcta)
    avg_time = sum(a.tiempo_respuesta_segundos or 0 for a in answers) / total if total else 0

    return {
        "puntuacion_final": session.puntuacion_total,
        "porcentaje_aciertos": (correct / total) * 100 if total else 0,
        "tiempo_promedio": round(avg_time, 2),
        "respuestas": answers
    }

@router.get("/questions/difficult", summary="Preguntas más difíciles", description="Lista las preguntas con mayor cantidad de respuestas incorrectas")
def difficult_questions(db: Session = Depends(get_db)):
    return db.query(
        Question.pregunta,
        func.count(Answer.id).label("respondidas"),
        func.sum(func.case((Answer.es_correcta == False, 1), else_=0)).label("incorrectas")
    ).join(Answer, Answer.question_id == Question.id).group_by(Question.id).order_by(func.sum(func.case((Answer.es_correcta == False, 1), else_=0)).desc()).all()

@router.get("/categories", summary="Rendimiento por categoría", description="Obtiene el rendimiento promedio de respuestas por cada categoría")
def category_stats(db: Session = Depends(get_db)):
    data = db.query(
        Question.categoria,
        func.count(Answer.id),
        func.sum(func.case((Answer.es_correcta == True, 1), else_=0))
    ).join(Answer, Answer.question_id == Question.id).group_by(Question.categoria).all()

    result = []
    for cat, total, correct in data:
        result.append({
            "categoria": cat,
            "total_respuestas": total,
            "porcentaje_aciertos": (correct / total) * 100 if total else 0
        })

    return result
