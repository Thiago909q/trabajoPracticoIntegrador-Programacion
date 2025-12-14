from sqlalchemy.orm import Session
from app.models.quiz_session import QuizSession
from app.models.answer import Answer
from datetime import datetime

def finalize_session(db: Session, session_id: int):
    session = db.query(QuizSession).filter(QuizSession.id == session_id).first()
    if not session:
        return None

    answers = db.query(Answer).filter(Answer.quiz_session_id == session_id).all()

    correctas = sum(1 for a in answers if a.es_correcta)
    total = len(answers)

    session.preguntas_correctas = correctas
    session.preguntas_respondidas = total
    session.puntuacion_total = correctas * 10
    session.estado = "completado"
    session.fecha_fin = datetime.utcnow()

    if answers:
        session.tiempo_total_segundos = sum(a.tiempo_respuesta_segundos or 0 for a in answers)

    db.commit()
    db.refresh(session)
    return session
