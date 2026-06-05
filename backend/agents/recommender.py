import os
import re
from crewai import Agent, Task, Crew
from agents import crear_llm

# ── Mapa completo: palabras clave → clave del hint en la BD ──────────────────
_HINTS_MAP: dict[str, list[str]] = {
    "dp":               ["dp", "dinamica", "dinámica", "programacion dinamica",
                         "memoiz", "tabulation", "knapsack", "mochila",
                         "longest", "subsecuencia", "kadane"],
    "arrays":           ["array", "arreglo", "arreglos", "lista", "secuencia",
                         "subarreglo", "sub-arreglo", "subarray"],
    "grafos":           ["grafo", "graph", "grafos", "nodo", "arista",
                         "conexo", "componente"],
    "dijkstra":         ["dijkstra", "camino corto", "distancia minima",
                         "distancia mínima", "ponderado", "shortest path"],
    "bfs":              ["bfs", "anchura", "breadth", "nivel por nivel", "flood fill"],
    "dfs":              ["dfs", "profundidad", "depth", "recorrido en profundidad"],
    "busqueda_binaria": ["busqueda binaria", "búsqueda binaria", "binary search",
                         "lower_bound", "upper_bound"],
    "dos_punteros":     ["dos punteros", "two pointer", "ventana deslizante",
                         "sliding window"],
    "greedy":           ["greedy", "voraz", "codicia"],
    "matematica":       ["matematica", "matemática", "numero primo", "número primo",
                         "divisores", "mcd", "mcm", "modular"],
    "cadenas":          ["cadena", "string", "strings", "palindromo", "palíndromo",
                         "subcadena", "sufijo", "prefijo"],
    "recursion":        ["recursion", "recursión", "backtracking", "fuerza bruta"],
    "geometria":        ["geometria", "geometría", "punto", "segmento",
                         "area", "área", "distancia euclidiana"],
    "ordenamiento":     ["ordenar", "sort", "sorting", "ordenamiento", "mergesort"],
    "sumas_prefijas":   ["suma prefijo", "prefix sum", "suma acumulada"],
    "cola_prioridad":   ["priority queue", "heap", "cola prioridad"],
    "arboles":          ["arbol", "árbol", "tree", "binary tree", "bst"],
}


def _extraer_hint_y_nivel(consulta: str) -> tuple[str, str | None]:
    """
    Extrae hint y nivel de la consulta con palabras clave.
    Retorna nivel=None cuando el usuario NO especifica nivel
    (en ese caso la búsqueda no filtrará por nivel).
    """
    texto = consulta.lower()

    # Detectar nivel solo si el usuario lo menciona explícitamente
    nivel: str | None = None
    if any(w in texto for w in ["dificil", "difícil", "hard", "avanzado", "complejo"]):
        nivel = "dificil"
    elif any(w in texto for w in ["medio", "medium", "intermedio", "moderado"]):
        nivel = "medio"
    elif any(w in texto for w in ["facil", "fácil", "easy", "sencillo", "básico", "basico", "simple"]):
        nivel = "facil"

    # Detectar hint
    hint = "general"
    for topico, palabras in _HINTS_MAP.items():
        if any(p in texto for p in palabras):
            hint = topico
            break

    return hint, nivel


def _formatear_problemas_db(problemas: list, hint: str, nivel: str | None) -> str:
    """Formatea lista de problemas de la BD en markdown."""
    nivel_texto = nivel or "cualquier nivel"
    hint_texto = hint.replace("_", " ") if hint != "general" else "varios tópicos"
    cabecera = (
        f"Aquí tienes problemas recomendados de la base de datos local "
        f"(**{hint_texto}** · nivel: **{nivel_texto}**):\n"
    )
    lineas = [cabecera]
    for i, p in enumerate(problemas, 1):
        lineas.append(f"{i}. **{p.title}**")
        lineas.append(f"   - Nivel: {p.level}")
        lineas.append(f"   - Tópicos: {p.hints}")
        if p.link:
            lineas.append(f"   - Enlace: [{p.source or 'Ver problema'}]({p.link})")
        if p.description:
            desc = p.description[:120] + ("..." if len(p.description) > 120 else "")
            lineas.append(f"   - Descripción: {desc}")
        lineas.append("")
    lineas.append("¿Te gustaría hints o ayuda con alguno de estos problemas?")
    return "\n".join(lineas)


def _guardar_de_texto_agente(texto: str, nivel: str, hint: str) -> None:
    """Parsea el texto del agente web e intenta guardar problemas en SQLite."""
    from database.models import insert_problem, problem_exists, Problem

    patron_cf = r'https://codeforces\.com/(?:problemset/problem|contest/\d+/problem)/[\w/]+'
    patron_titulo = r'\*{1,2}([^*\n|]{4,80}?)\*{1,2}'

    urls = re.findall(patron_cf, texto)
    titulos_raw = re.findall(patron_titulo, texto)
    titulos = [t.strip() for t in titulos_raw if len(t.strip()) >= 4]

    guardados = 0
    for i, url in enumerate(urls[:5]):
        titulo = titulos[i] if i < len(titulos) else f"Problema CF {i + 1}"
        titulo = titulo[:200]
        if not problem_exists(titulo):
            insert_problem(Problem(
                title=titulo,
                level=nivel,
                hints=hint,
                source="Codeforces",
                link=url,
            ))
            guardados += 1

    if guardados:
        import logging
        logging.getLogger(__name__).info(f"Guardados {guardados} problemas nuevos en SQLite.")


def _buscar_en_web(consulta: str, hint: str, nivel: str | None) -> str:
    """Usa SerperDevTool + agente CrewAI para buscar en Codeforces."""
    serper_key = os.getenv("SERPER_API_KEY", "")
    nivel_texto = nivel or "cualquier nivel"
    hint_texto = hint.replace("_", " ")

    # Verificar que la clave Serper sea válida antes de intentar la búsqueda
    if not serper_key or serper_key in ("tu_api_key_aqui", ""):
        return (
            f"No encontré problemas de **{hint_texto}** "
            f"(nivel: {nivel_texto}) en la base de datos local.\n\n"
            "La búsqueda web no está configurada. "
            "Para habilitarla agrega tu `SERPER_API_KEY` en el archivo `.env`.\n\n"
            "Puedes buscar directamente en:\n"
            f"- [Codeforces Problemset](https://codeforces.com/problemset)"
            f" — filtra por etiqueta *{hint_texto}*\n"
            f"- Búsqueda sugerida: `codeforces {hint_texto} {nivel_texto}`"
        )

    try:
        from crewai_tools import SerperDevTool
        herramienta = SerperDevTool()
    except Exception as e:
        return f"No se pudo inicializar la búsqueda web: {e}"

    llm = crear_llm(temperature=0.1)
    termino = f"codeforces problem {hint_texto} {nivel or ''}".strip()

    agente = Agent(
        role="Buscador de Problemas de Programación Competitiva",
        goal="Encontrar problemas de CP en Codeforces con sus enlaces directos.",
        backstory=(
            "Eres un experto en encontrar problemas de CP educativos y bien formulados. "
            "Siempre incluyes los enlaces completos a Codeforces."
        ),
        tools=[herramienta],
        llm=llm,
        verbose=False,
        allow_delegation=False,
    )

    tarea = Task(
        description=(
            f"Busca 3 problemas de Codeforces sobre '{hint_texto}' "
            f"de nivel '{nivel_texto}'.\n\n"
            f"Usa la búsqueda con: \"{termino} site:codeforces.com\"\n\n"
            "Para cada problema devuelve:\n"
            "- **Título del problema** (en negrita)\n"
            "- Nivel: facil/medio/dificil\n"
            "- Tópicos: separados por coma\n"
            "- Enlace: URL completa de Codeforces\n"
            "- Descripción: 1-2 oraciones\n"
        ),
        expected_output="Lista de 3 problemas de Codeforces formateados con título, nivel, tópicos, enlace y descripción.",
        agent=agente,
    )

    try:
        crew = Crew(agents=[agente], tasks=[tarea], verbose=False)
        resultado = crew.kickoff()
        texto = (resultado.raw if hasattr(resultado, "raw") else str(resultado)).strip()
        _guardar_de_texto_agente(texto, nivel or "medio", hint)
        return f"Resultados encontrados en Codeforces:\n\n{texto}"
    except Exception as e:
        error = str(e)
        if "403" in error or "Unauthorized" in error or "401" in error:
            return (
                f"La búsqueda web falló (SERPER_API_KEY inválida o expirada).\n\n"
                f"Busca manualmente: `codeforces {hint_texto} {nivel_texto}`\n"
                f"→ [Codeforces Problemset](https://codeforces.com/problemset)"
            )
        raise


def recomendar_problemas(consulta: str) -> str:
    """
    Recomienda problemas de CP.

    Flujo:
      1. Extrae hint y nivel de la consulta.
      2. Busca en SQLite por hint (y nivel si fue especificado).
      3. Si no hay resultados con ese hint, busca solo por nivel.
      4. Si aún no hay nada, busca en la web vía Serper + LLM.
    """
    from database.models import get_problems_by_hint, get_problems_by_level

    hint, nivel = _extraer_hint_y_nivel(consulta)

    # ── 1. Buscar en SQLite por hint (+ nivel opcional) ──────────────────────
    if hint != "general":
        problemas = get_problems_by_hint(hint, nivel)
        if problemas:
            return _formatear_problemas_db(problemas, hint, nivel)

        # Si especificó nivel y no encontró nada, intenta sin filtrar por nivel
        if nivel is not None:
            problemas_sin_nivel = get_problems_by_hint(hint, level=None)
            if problemas_sin_nivel:
                return _formatear_problemas_db(problemas_sin_nivel, hint, nivel=None)

    # ── 2. Fallback: buscar por nivel si se especificó ────────────────────────
    if nivel is not None:
        problemas_nivel = get_problems_by_level(nivel, limit=5)
        if problemas_nivel:
            return _formatear_problemas_db(problemas_nivel, "general", nivel)

    # ── 3. Buscar en la web ───────────────────────────────────────────────────
    return _buscar_en_web(consulta, hint, nivel)
