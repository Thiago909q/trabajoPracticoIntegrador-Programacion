Proyecto backend desarrollado con FastAPI para gestionar un sistema de quiz interactivo.
Permite administrar preguntas, sesiones de quiz, respuestas de usuarios y estadísticas generales.

El objetivo del proyecto es aplicar conceptos de APIs REST, bases de datos, validación de datos y lógica de negocio.

Tecnologías utilizadas

Python 3.8+
FastAPI
SQLAlchemy
SQLite
Pydantic
Uvicorn

Inicializar el proyecto desde cero

1. Clonar el repositorio
   git clone https://github.com/Thiago909q/trabajoPracticoIntegrador-Programacion.git

cd ProyectoFinalProgramacion

2. Crear y activar entorno virtual
   python -m venv venv

Linux / Mac:

source venv/bin/activate

Windows:

venv\Scripts\activate

3. Instalar dependencias
   pip install -r requirements.txt

4. Ejecutar el proyecto
   uvicorn app.main:app --reload

La API queda disponible en:

http://localhost:8000

Documentación Swagger: http://localhost:8000/docs

Uso básico de la API

La API se prueba completamente desde Swagger UI.

Métodos GET

Se utilizan para obtener información.

Ejemplos:

Obtener todas las preguntas

Obtener una pregunta por ID

Listar sesiones de quiz

Consultar estadísticas

No modifican datos, solo consultan.

Métodos POST

Se utilizan para crear nuevos registros.

Ejemplos:

Crear una pregunta

Iniciar una sesión de quiz

Registrar una respuesta

Crear preguntas en formato bulk

Requieren enviar un body en formato JSON.

Métodos PUT

Se utilizan para actualizar información existente.

Ejemplos:

Actualizar una pregunta

Corregir una respuesta

Finalizar una sesión de quiz

Modifican registros ya creados.

Métodos DELETE

Se utilizan para eliminar registros.

Ejemplos:

Eliminar una pregunta (soft delete)

Eliminar una sesión de quiz

En el caso de preguntas, no se eliminan físicamente sino que se marcan como inactivas.

Flujo básico de uso del sistema

Crear preguntas

Iniciar una sesión de quiz

Registrar respuestas del usuario

Finalizar la sesión de quiz

Consultar estadísticas
