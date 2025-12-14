from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.quiz_session import QuizSession
from app.schemas.quiz_session import QuizSessionCreate
from app.services.quiz_service import finalize_session

router = APIRouter(
    prefix="/quiz-sessions",
    tags=["Sesiones de Quiz"]
)

@router.get("/", summary="Listar sesiones", description="Obtiene un listado de sesiones de quiz con paginación")
def list_sessions(db: Session = Depends(get_db), skip: int = 0, limit: int = 10):
    return db.query(QuizSession).offset(skip).limit(limit).all()

@router.get("/{session_id}", summary="Obtener sesión por ID", description="Obtiene el detalle completo de una sesión de quiz")
def get_session(session_id: int, db: Session = Depends(get_db)):
    session = db.query(QuizSession).filter(QuizSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")
    return session

@router.post("/", summary="Iniciar sesión de quiz", description="Crea una nueva sesión de quiz en estado en_progreso")
def start_session(data: QuizSessionCreate, db: Session = Depends(get_db)):
    session = QuizSession(usuario_nombre=data.usuario_nombre)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session

@router.put("/{session_id}/complete", summary="Finalizar sesión", description="Finaliza una sesión de quiz y calcula la puntuación final")
def complete_session(session_id: int, db: Session = Depends(get_db)):
    result = finalize_session(db, session_id)
    if not result:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")
    return result

@router.delete("/{session_id}", summary="Eliminar sesión", description="Elimina una sesión de quiz del sistema")
def delete_session(session_id: int, db: Session = Depends(get_db)):
    session = db.query(QuizSession).filter(QuizSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    db.delete(session)
    db.commit()
    return {"eliminada": True}
