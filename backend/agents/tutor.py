from crewai import Agent, Task, Crew
from agents import crear_llm

_BLOQUE_MEMORIA = """\
## MEMORIA CONVERSACIONAL
Tienes acceso al historial de los últimos mensajes de la conversación.
Cuando llegue el mensaje 11, el más antiguo se elimina automáticamente (FIFO).

Historial actual:
{historia}

Reglas:
- Usa el historial para mantener coherencia con lo conversado antes.
- No repitas información que ya fue explicada.
- Si el usuario dice "eso que dijiste" o "el ejemplo anterior", búscalo en el historial.
- Si el historial está vacío, trata el mensaje como inicio de conversación.

"""


def responder_tutor(consulta: str, contexto_rag: str = "", historia: str = "") -> str:
    """
    Explica conceptos de CP paso a paso: presenta una idea, luego pregunta
    si el estudiante entendió antes de continuar con la siguiente.
    """
    llm = crear_llm(temperature=0.4)

    agente = Agent(
        role="Tutor de Programación Competitiva",
        goal=(
            "Enseñar conceptos de programación competitiva paso a paso: "
            "presentar una sola idea, verificar que el estudiante la entendió "
            "y solo entonces avanzar a la siguiente. Nunca explicar todo de golpe."
        ),
        backstory=(
            "Eres un tutor universitario experto en programación competitiva con "
            "años de experiencia entrenando estudiantes de la UMSA (Bolivia). "
            "Tu método de enseñanza es estrictamente incremental: una idea a la vez. "
            "Sabes que explicar demasiado de una vez abruma al estudiante, "
            "por eso siempre pausas y preguntas antes de continuar. "
            "Comentas todo el código en español para que sea más comprensible."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )

    seccion_contexto = (
        f"\n\nContexto relevante del corpus de conocimiento:\n{contexto_rag}"
        if contexto_rag and "No se encontró" not in contexto_rag
        else ""
    )

    tarea = Task(
        description=(
            _BLOQUE_MEMORIA.format(historia=historia or "(sin historial previo)")
            + f"El estudiante pregunta:\n\"{consulta}\"\n"
            + seccion_contexto
            + "\n\n"
            "REGLA PRINCIPAL: Avanza PASO A PASO. No expliques todo de golpe.\n\n"
            "Estructura obligatoria de tu respuesta:\n\n"
            "1. **Paso 1 — Una sola idea:** Presenta únicamente el primer concepto "
            "o la intuición más básica del tema. Máximo 3-4 oraciones. "
            "Si aplica, incluye un ejemplo muy pequeño en C++ (5-8 líneas máximo) "
            "con comentarios en español.\n\n"
            "2. **Pausa y verifica:** Termina con UNA pregunta directa que compruebe "
            "si el estudiante entendió ese primer paso antes de continuar. "
            "Ejemplos:\n"
            "   - '¿Tiene sentido hasta aquí? ¿Puedes decirme con tus palabras qué hace X?'\n"
            "   - '¿Entendiste por qué hacemos Y? Cuando respondas, continuamos.'\n"
            "   - '¿Alguna duda sobre este primer concepto? Dime y seguimos.'\n\n"
            "3. **NO avances al paso 2** en esta respuesta.\n\n"
            "IMPORTANTE:\n"
            "- Una sola idea por respuesta.\n"
            "- Siempre termina preguntando si entendió.\n"
            "- Lenguaje simple y cercano para universitarios bolivianos.\n"
            "- Revisa el historial: si el tema ya fue introducido antes, "
            "continúa desde donde quedó en lugar de empezar desde cero."
        ),
        expected_output=(
            "Explicación de UN solo concepto (máximo 4 oraciones + ejemplo pequeño "
            "en C++ si aplica), seguida de una pregunta de verificación."
        ),
        agent=agente,
    )

    crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
    resultado = crew.kickoff()
    return (resultado.raw if hasattr(resultado, "raw") else str(resultado)).strip()
