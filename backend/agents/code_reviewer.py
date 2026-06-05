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
- No repitas observaciones que ya hiciste sobre versiones anteriores del código.
- Si el usuario dice "corregí eso", verifica en el historial qué se corrigió.
- Si el historial está vacío, trata el mensaje como inicio de conversación.

"""


def revisar_codigo(consulta: str, contexto_rag: str = "", historia: str = "") -> str:
    """
    Analiza código C++ buscando TLE, MLE, errores lógicos, overflow y casos borde.
    """
    llm = crear_llm(temperature=0.2)

    agente = Agent(
        role="Revisor de Código C++ para Programación Competitiva",
        goal=(
            "Analizar código C++ identificando TLE, MLE, errores lógicos, overflow "
            "y casos borde, explicando pedagógicamente cada observación."
        ),
        backstory=(
            "Eres un revisor de código experto en C++ para programación competitiva. "
            "Has revisado miles de submissions en Codeforces y SPOJ. Tu especialidad "
            "es identificar exactamente por qué un código falla: no solo el síntoma "
            "(TLE/WA), sino la causa raíz. Explicas con ejemplos concretos y siempre "
            "justificas tus sugerencias para que el estudiante aprenda el patrón."
        ),
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )

    seccion_contexto = (
        f"\n\nConceptos técnicos relevantes del corpus:\n{contexto_rag}"
        if contexto_rag and "No se encontró" not in contexto_rag
        else ""
    )

    tarea = Task(
        description=(
            _BLOQUE_MEMORIA.format(historia=historia or "(sin historial previo)")
            + f"Revisa este código C++ o consulta del estudiante:\n\n{consulta}\n"
            + seccion_contexto
            + "\n\n"
            "Analiza sistemáticamente:\n\n"
            "**1. Complejidad Temporal (TLE):** Calcula la complejidad actual. "
            "Si puede dar TLE, explica por qué y sugiere la optimización.\n\n"
            "**2. Uso de Memoria (MLE):** Arreglos grandes, recursión profunda, "
            "estructuras innecesarias.\n\n"
            "**3. Errores Lógicos:** Casos donde el resultado es incorrecto. "
            "Identifica casos borde específicos.\n\n"
            "**4. Overflow:** Operaciones que superan 2×10^9. ¿Se necesita long long?\n\n"
            "**5. Casos Borde:** Prueba n=0, n=1, valores negativos, mínimo y máximo.\n\n"
            "**6. Correcciones:** Código C++ corregido con comentarios en español "
            "que expliquen el porqué de cada cambio.\n\n"
            "Si el código está correcto, dilo claramente."
        ),
        expected_output=(
            "Revisión con análisis de TLE, MLE, errores lógicos, overflow y casos borde. "
            "Correcciones en C++ comentadas en español."
        ),
        agent=agente,
    )

    crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
    resultado = crew.kickoff()
    return (resultado.raw if hasattr(resultado, "raw") else str(resultado)).strip()
