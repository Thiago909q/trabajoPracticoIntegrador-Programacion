from fastapi import FastAPI
from app.database import Base, engine
from app.routers import questions, quiz_sessions, statistics, answers

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Quiz Interactivo",
    description="Sistema backend para gestión de quizzes, sesiones, respuestas y estadísticas",
    version="1.0.0"
)

app.include_router(questions.router)
app.include_router(quiz_sessions.router)
app.include_router(answers.router)
app.include_router(statistics.router)
