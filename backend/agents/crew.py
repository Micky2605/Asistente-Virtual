"""
Orquestador principal del sistema multiagente.
Flujo: clasificar → RAG → agente especializado → pedagógico → citador → respuesta final.
"""
import sys
from pathlib import Path

_BACKEND = Path(__file__).parent.parent
if str(_BACKEND) not in sys.path:
    sys.path.insert(0, str(_BACKEND))

from agents.classifier import clasificar
from agents.tutor import responder_tutor
from agents.trainer import dar_hints
from agents.code_reviewer import revisar_codigo
from agents.strategist import sugerir_estrategia
from agents.recommender import recomendar_problemas
from agents.pedagogical import revisar_pedagogicamente
from agents.citation import agregar_citas
from rag.retriever import search, format_context

MENSAJE_FUERA_DE_SCOPE = (
    "Lo siento, mi especialidad es exclusivamente la **programación competitiva en C++**. "
    "Solo puedo ayudarte con:\n\n"
    "- 📚 Conceptos y algoritmos de CP (DP, grafos, búsqueda binaria, etc.)\n"
    "- 🧩 Ayuda con problemas específicos (hints progresivos)\n"
    "- 🔍 Revisión de tu código C++\n"
    "- 💡 Estrategia para resolver un problema nuevo\n"
    "- 📝 Recomendación de problemas para practicar\n"
    "- 🛠️ Plantillas de código en C++\n\n"
    "¿Tienes alguna consulta sobre programación competitiva?"
)


def _formatear_historia(historia: list[dict]) -> str:
    """
    Convierte la lista de mensajes en texto plano para inyectar en los prompts.
    Formato: 'Usuario: ...' / 'Asistente: ...' por línea.
    """
    if not historia:
        return "(sin historial previo — inicio de conversación)"
    return "\n".join(f"{m['rol']}: {m['contenido']}" for m in historia)


def run_crew(mensaje_usuario: str, historia: list[dict] | None = None) -> str:
    """
    Pipeline principal del asistente virtual.

    1. Clasificador detecta el tipo de consulta.
    2. RAG recupera contexto relevante del corpus.
    3. Agente especializado genera la respuesta (con historial).
    4. Revisor pedagógico refina la respuesta.
    5. Citador adjunta las fuentes.
    """
    historia_texto = _formatear_historia(historia or [])

    # ── 1. Clasificar ─────────────────────────────────────────────────────────
    tipo = clasificar(mensaje_usuario)

    if tipo == "OTRO":
        return MENSAJE_FUERA_DE_SCOPE

    # ── 2. Recuperar contexto RAG ─────────────────────────────────────────────
    fuentes: list[dict] = []
    contexto_rag = ""

    if tipo != "RECOMENDACION_PROBLEMA":
        fuentes = search(mensaje_usuario, top_k=3)
        contexto_rag = format_context(fuentes)

    # ── 3. Agente especializado ───────────────────────────────────────────────
    if tipo == "CONCEPTUAL":
        respuesta = responder_tutor(mensaje_usuario, contexto_rag, historia_texto)

    elif tipo == "EJERCICIO":
        respuesta = dar_hints(mensaje_usuario, contexto_rag, historia_texto)

    elif tipo == "REVISION_CODIGO":
        respuesta = revisar_codigo(mensaje_usuario, contexto_rag, historia_texto)

    elif tipo == "ESTRATEGIA":
        respuesta = sugerir_estrategia(mensaje_usuario, contexto_rag, historia_texto)

    elif tipo == "RECOMENDACION_PROBLEMA":
        respuesta = recomendar_problemas(mensaje_usuario)

    elif tipo == "PLANTILLA":
        consulta_plantilla = (
            f"Proporciona una plantilla completa en C++ con comentarios en español para: "
            f"{mensaje_usuario}"
        )
        respuesta = responder_tutor(consulta_plantilla, contexto_rag, historia_texto)

    else:
        respuesta = responder_tutor(mensaje_usuario, contexto_rag, historia_texto)

    # ── 4. Revisor pedagógico ─────────────────────────────────────────────────
    respuesta_refinada = revisar_pedagogicamente(respuesta)

    # ── 5. Citas ──────────────────────────────────────────────────────────────
    respuesta_final = agregar_citas(respuesta_refinada, fuentes)

    return respuesta_final
