from crewai import Agent, Task, Crew
from agents import crear_llm

TIPOS_VALIDOS = frozenset({
    "CONCEPTUAL", "EJERCICIO", "REVISION_CODIGO",
    "ESTRATEGIA", "RECOMENDACION_PROBLEMA", "PLANTILLA", "OTRO",
})


def clasificar(consulta: str) -> str:
    """
    Analiza la consulta del usuario y retorna su tipo.
    Posibles valores: CONCEPTUAL / EJERCICIO / REVISION_CODIGO /
                      ESTRATEGIA / RECOMENDACION_PROBLEMA / PLANTILLA / OTRO
    """
    llm = crear_llm(temperature=0.0)  # determinista para clasificación

    agente = Agent(
        role="Clasificador de consultas de programación competitiva",
        goal=(
            "Determinar con exactitud el tipo de consulta del usuario "
            "para dirigirlo al agente especializado correcto."
        ),
        backstory=(
            "Eres un clasificador experto en programación competitiva. "
            "Analizas mensajes de estudiantes universitarios y detectas "
            "si quieren aprender un concepto, resolver un ejercicio, "
            "revisar su código, elegir una estrategia, conseguir problemas "
            "para practicar, obtener una plantilla de código u otra cosa fuera del alcance."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )

    tarea = Task(
        description=(
            f"Clasifica esta consulta de un estudiante universitario:\n\n"
            f'"{consulta}"\n\n'
            "Categorías disponibles:\n"
            "- CONCEPTUAL: pregunta sobre un algoritmo, técnica o concepto de CP\n"
            "- EJERCICIO: pide ayuda o hints para resolver un problema específico\n"
            "- REVISION_CODIGO: quiere que revisen su código C++\n"
            "- ESTRATEGIA: dado un problema, quiere saber qué algoritmo o técnica aplicar\n"
            "- RECOMENDACION_PROBLEMA: pide problemas para practicar por tópico/nivel\n"
            "- PLANTILLA: pide una plantilla de código (BFS, Dijkstra, DP, etc.)\n"
            "- OTRO: consulta fuera del alcance de programación competitiva en C++"
        ),
        expected_output=(
            "Una sola palabra, exactamente una de estas: "
            "CONCEPTUAL, EJERCICIO, REVISION_CODIGO, ESTRATEGIA, "
            "RECOMENDACION_PROBLEMA, PLANTILLA, OTRO"
        ),
        agent=agente,
    )

    crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
    resultado = crew.kickoff()
    texto = resultado.raw if hasattr(resultado, "raw") else str(resultado)
    return _extraer_tipo(texto)


def _extraer_tipo(texto: str) -> str:
    """Extrae el tipo válido del texto de respuesta del agente."""
    texto_upper = texto.strip().upper()
    for tipo in TIPOS_VALIDOS:
        if tipo in texto_upper:
            return tipo
    return "OTRO"
