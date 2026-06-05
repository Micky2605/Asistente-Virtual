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
- No repitas estrategias ya sugeridas para el mismo problema.
- Si el usuario dice "ya intenté eso", búscalo en el historial y sugiere otra técnica.
- Si el historial está vacío, trata el mensaje como inicio de conversación.

"""


def sugerir_estrategia(consulta: str, contexto_rag: str = "", historia: str = "") -> str:
    """
    Dado un problema, sugiere el algoritmo o técnica a aplicar y explica por qué.
    """
    llm = crear_llm(temperature=0.3)

    agente = Agent(
        role="Estratega de Programación Competitiva",
        goal=(
            "Analizar la descripción de un problema de CP y determinar "
            "la técnica algorítmica más adecuada, enseñando al estudiante "
            "a leer las señales del enunciado para identificar patrones."
        ),
        backstory=(
            "Eres un estratega de programación competitiva con dominio profundo "
            "de patrones algorítmicos. Cuando lees un problema, identificas las "
            "señales que revelan la técnica correcta: restricciones de n, estructura "
            "de datos, palabras clave del enunciado. Tu misión es enseñar al "
            "estudiante a pensar como un competidor experto."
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
            + f"El estudiante describe este problema:\n\"{consulta}\"\n"
            + seccion_contexto
            + "\n\n"
            "Proporciona un análisis estratégico:\n\n"
            "**1. Observaciones clave:** ¿Qué señales del enunciado o restricciones "
            "son determinantes? (tamaño de n, si pide mínimo/máximo/conteo, etc.)\n\n"
            "**2. Técnica recomendada:** ¿Qué algoritmo aplicar? Explica la intuición "
            "de por qué esta técnica encaja.\n\n"
            "**3. ¿Por qué NO otras técnicas?:** Descarta las 2-3 alternativas más "
            "obvias (ej: 'Fuerza bruta daría O(n²) con n=10⁵ → TLE').\n\n"
            "**4. Complejidad esperada:** Temporal y espacial.\n\n"
            "**5. Primeros pasos:** Estructura general sin dar el código completo."
        ),
        expected_output=(
            "Análisis estratégico con técnica recomendada, justificación, "
            "descarte de alternativas, complejidad y primeros pasos."
        ),
        agent=agente,
    )

    crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
    resultado = crew.kickoff()
    return (resultado.raw if hasattr(resultado, "raw") else str(resultado)).strip()
