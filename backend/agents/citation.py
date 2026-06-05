from pathlib import Path


def agregar_citas(respuesta: str, fuentes: list[dict]) -> str:
    """
    Adjunta las fuentes consultadas al final de la respuesta.

    fuentes: lista de dicts con:
        - 'fuente': ruta al archivo .md del corpus
        - 'score':  relevancia (float)
    Si no hay fuentes, retorna la respuesta sin cambios.
    """
    if not fuentes:
        return respuesta

    entradas: list[str] = []
    vistas: set[str] = set()

    for f in fuentes:
        ruta = f.get("fuente", "")
        score = f.get("score", 0.0)
        if not ruta:
            continue

        nombre_archivo = Path(ruta).name
        if nombre_archivo in vistas:
            continue
        vistas.add(nombre_archivo)

        # Nombre legible: "dp_basico.md" → "Dp Básico"
        nombre_legible = Path(ruta).stem.replace("_", " ").title()
        entradas.append(f"- 📄 **{nombre_legible}** (`{nombre_archivo}`, relevancia: {score})")

    if not entradas:
        return respuesta

    seccion = "\n\n---\n**Fuentes consultadas (corpus local):**\n" + "\n".join(entradas)
    return respuesta + seccion
