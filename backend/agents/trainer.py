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
- No repitas un hint que ya diste antes.
- Si el usuario respondió al hint anterior, evalúa si va bien y decide el siguiente paso.
- Si el historial está vacío, trata el mensaje como inicio de conversación.

"""


def dar_hints(consulta: str, contexto_rag: str = "", historia: str = "") -> str:
    """
    Ayuda con un problema de CP dando UN solo hint a la vez y preguntando
    si el estudiante lo entendió antes de ofrecer el siguiente.
    """
    llm = crear_llm(temperature=0.3)

    agente = Agent(
        role="Entrenador de Problemas de Programación Competitiva",
        goal=(
            "Guiar al estudiante hacia la solución de un problema de CP "
            "dando UN hint a la vez, pausando para verificar que lo entendió "
            "antes de dar el siguiente. Nunca revelar la solución completa."
        ),
        backstory=(
            "Eres un entrenador experto en competencias de programación con "
            "experiencia en ICPC y olimpiadas nacionales de informática. "
            "Tu filosofía es que el estudiante debe llegar a la solución por sí mismo: "
            "tú solo abres la puerta justa para que avance. "
            "Nunca das dos hints a la vez. Siempre preguntas si entendió antes de continuar."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )

    seccion_contexto = (
        f"\n\nInformación técnica del corpus de conocimiento:\n{contexto_rag}"
        if contexto_rag and "No se encontró" not in contexto_rag
        else ""
    )

    tarea = Task(
        description=(
            _BLOQUE_MEMORIA.format(historia=historia or "(sin historial previo)")
            + f"El estudiante pide ayuda con este problema:\n\"{consulta}\"\n"
            + seccion_contexto
            + "\n\n"
            "REGLA PRINCIPAL: Da UN solo hint y pausa. No des todos los hints de golpe.\n\n"
            "Estructura obligatoria de tu respuesta:\n\n"
            "1. **Hint (el único que das ahora):** Una observación vaga pero útil "
            "sobre la naturaleza del problema. No menciones el algoritmo todavía. "
            "Observa: el rango de n, qué tipo de respuesta pide el problema "
            "(mínimo, máximo, conteo), o una propiedad clave de los datos.\n\n"
            "2. **Pausa y verifica:** Haz UNA pregunta para saber si el estudiante "
            "ya tiene una idea. Ejemplos:\n"
            "   - '¿Eso te da alguna idea de qué técnica usar? Cuéntame qué pensaste.'\n"
            "   - '¿Pudiste avanzar con esa pista? Si no, dime y te doy otro hint.'\n\n"
            "3. **NO des el siguiente hint todavía.**\n\n"
            "IMPORTANTE:\n"
            "- Un solo hint por respuesta.\n"
            "- Nunca escribas código C++.\n"
            "- Nunca des la respuesta directamente.\n"
            "- Revisa el historial: si ya diste hints antes sobre este problema, "
            "da el siguiente en la secuencia (no repitas el mismo).\n"
            "- Si el usuario respondió bien al hint anterior, reconócelo y avanza."
        ),
        expected_output=(
            "Un solo hint vago, seguido de una pregunta para verificar "
            "si el estudiante entendió o quiere continuar."
        ),
        agent=agente,
    )

    crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
    resultado = crew.kickoff()
    return (resultado.raw if hasattr(resultado, "raw") else str(resultado)).strip()
