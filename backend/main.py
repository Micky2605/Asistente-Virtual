import logging
import traceback
from collections import deque
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database.db import init_db

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("asistente_cp")

# ── Memoria conversacional (FIFO, máx 10 mensajes por sesión) ─────────────────
# Clave: conversation_id  |  Valor: deque con los últimos 10 mensajes
_historiales: dict[str, deque] = {}
_MAX_HISTORIAL = 10


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    logger.info("Base de datos inicializada.")
    yield


app = FastAPI(
    title="Asistente CP — UMSA",
    description="Asistente virtual para programación competitiva en C++",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MensajeEntrada(BaseModel):
    message: str
    conversation_id: str = "default"   # el frontend lo genera; "default" para retrocompat.


class RespuestaSalida(BaseModel):
    response: str


@app.get("/")
def raiz():
    return {"status": "ok"}


@app.post("/chat", response_model=RespuestaSalida)
def chat(cuerpo: MensajeEntrada):
    logger.info(f"POST /chat [{cuerpo.conversation_id[:8]}] — {cuerpo.message[:80]!r}")

    # Obtener o crear historial de esta sesión
    sid = cuerpo.conversation_id
    if sid not in _historiales:
        _historiales[sid] = deque(maxlen=_MAX_HISTORIAL)
    historial = _historiales[sid]

    # Agregar el mensaje del usuario al historial ANTES de llamar a los agentes
    historial.append({"rol": "Usuario", "contenido": cuerpo.message})

    try:
        from agents.crew import run_crew
        respuesta = run_crew(cuerpo.message, list(historial))
        logger.info(f"Respuesta generada: {len(respuesta)} chars")

        # Guardar respuesta del asistente en el historial (truncada a 600 chars)
        historial.append({"rol": "Asistente", "contenido": respuesta[:600]})

        return {"response": respuesta}

    except Exception as e:
        tb = traceback.format_exc()
        print("\n" + "=" * 70)
        print("ERROR EN /chat")
        print("=" * 70)
        print(tb)
        print("=" * 70 + "\n")
        logger.error(f"Error en run_crew:\n{tb}")

        error_str = str(e)

        if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
            raise HTTPException(
                status_code=429,
                detail="El asistente alcanzó el límite de solicitudes. Intenta en unos segundos.",
            )
        if "401" in error_str or "403" in error_str or "API_KEY" in error_str.upper():
            raise HTTPException(
                status_code=401,
                detail="Error de autenticación. Verifica tu OPENAI_API_KEY en .env.",
            )
        raise HTTPException(status_code=500, detail=error_str)
