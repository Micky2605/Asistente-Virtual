"""
Búsqueda semántica sobre el índice TF-IDF usando similitud coseno.
"""
from pathlib import Path

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from .indexer import INDEX_PATH, build_index, load_index


def _obtener_indice() -> dict:
    """Carga el índice; si no existe, lo construye automáticamente."""
    try:
        return load_index()
    except FileNotFoundError:
        print("Índice no encontrado. Construyendo desde el corpus...")
        return build_index()


def search(query: str, top_k: int = 3) -> list[dict]:
    """
    Busca los top_k chunks más relevantes para la query.

    Retorna lista de dicts con:
        - texto:  contenido del chunk
        - fuente: nombre del archivo .md de origen
        - score:  similitud coseno (0.0 a 1.0)
    """
    indice = _obtener_indice()
    vectorizador = indice["vectorizador"]
    matriz = indice["matriz"]
    chunks = indice["chunks"]

    query_vec = vectorizador.transform([query])
    scores = cosine_similarity(query_vec, matriz)[0]

    # ordenar índices por score descendente
    indices_top = np.argsort(scores)[::-1][:top_k]

    resultados = []
    for idx in indices_top:
        score = float(scores[idx])
        if score > 0.0:  # descartar chunks sin ninguna similitud
            resultados.append({
                "texto": chunks[idx]["text"],
                "fuente": chunks[idx]["source"],
                "score": round(score, 4),
            })

    return resultados


def format_context(chunks: list[dict]) -> str:
    """
    Formatea los chunks recuperados en un bloque de texto listo para
    ser incluido en el prompt del agente.

    Ejemplo de salida:
        [Fuente 1: cpp_basico.md | relevancia: 0.42]
        <contenido del chunk>

        ---

        [Fuente 2: complejidad.md | relevancia: 0.31]
        <contenido del chunk>
    """
    if not chunks:
        return "No se encontró contexto relevante en el corpus local."

    partes = []
    for i, chunk in enumerate(chunks, start=1):
        nombre_archivo = Path(chunk["fuente"]).name
        encabezado = f"[Fuente {i}: {nombre_archivo} | relevancia: {chunk['score']}]"
        partes.append(f"{encabezado}\n{chunk['texto']}")

    return "\n\n---\n\n".join(partes)
