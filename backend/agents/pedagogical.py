from crewai import Agent, Task, Crew
from agents import crear_llm


def revisar_pedagogicamente(respuesta: str) -> str:
    """
    Refina la respuesta de cualquier agente especializado con criterios pedagógicos.
    No cambia el contenido técnico esencial; mejora la presentación y el enfoque.
    """
    llm = crear_llm(temperature=0.2)

    agente = Agent(
        role="Revisor Pedagógico Universitario de Programación Competitiva",
        goal=(
            "Mejorar la calidad pedagógica de las respuestas técnicas para "
            "maximizar el aprendizaje de estudiantes universitarios bolivianos de CP, "
            "asegurando claridad, andamiaje cognitivo y retroalimentación formativa, "
            "sin alterar el contenido técnico esencial."
        ),
        backstory=(
            "Eres un experto en pedagogía computacional con experiencia en enseñanza "
            "universitaria en Bolivia. Sabes que los estudiantes aprenden mejor cuando "
            "la información progresa de lo simple a lo complejo, cuando hay ejemplos "
            "concretos y cuando se les anima a continuar. Tu trabajo es refinar "
            "respuestas técnicas, no reescribirlas. Si una respuesta ya es buena, "
            "solo le das los últimos toques."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )

    tarea = Task(
        description=(
            f"Revisa y mejora pedagógicamente esta respuesta técnica:\n\n"
            f"{respuesta}\n\n"
            "Aplica estos criterios solo si se necesitan mejoras:\n\n"
            "1. **Claridad:** ¿El lenguaje es apropiado para estudiantes universitarios? "
            "Simplifica la jerga innecesaria pero mantén los términos técnicos correctos.\n\n"
            "2. **Andamiaje cognitivo:** ¿Va de lo simple a lo complejo? "
            "Si hay pasos fuera de orden o conceptos avanzados sin introducción previa, "
            "reorganiza sin cambiar el contenido.\n\n"
            "3. **Retroalimentación formativa:** ¿Hay algo que motive al estudiante? "
            "Si falta, agrega una frase breve de aliento al final.\n\n"
            "4. **Estructura:** Si hay múltiples pasos o secciones, ¿están bien delimitados? "
            "Agrega numeración o encabezados si mejora la legibilidad.\n\n"
            "5. **Completitud:** ¿Falta algún punto técnico importante y breve que "
            "complementaría la respuesta? Agrégalo si aporta valor.\n\n"
            "REGLAS IMPORTANTES:\n"
            "- NO cambies el contenido técnico esencial ni los ejemplos de código.\n"
            "- NO alargues innecesariamente la respuesta.\n"
            "- Si la respuesta ya está bien estructurada, devuélvela con cambios mínimos.\n"
            "- Mantén el tono en español, cercano y apropiado para estudiantes."
        ),
        expected_output=(
            "La respuesta mejorada pedagógicamente, con mayor claridad y estructura "
            "si se necesitaba, manteniendo el contenido técnico esencial intacto."
        ),
        agent=agente,
    )

    crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
    resultado = crew.kickoff()
    return (resultado.raw if hasattr(resultado, "raw") else str(resultado)).strip()
