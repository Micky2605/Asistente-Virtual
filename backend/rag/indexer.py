"""
Construye el índice TF-IDF a partir del corpus local (.md) y lo guarda en index.pkl.

Uso:
    cd backend
    python rag/indexer.py
"""
import pickle
import sys
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer

_BACKEND = Path(__file__).parent.parent
CORPUS_PATH = _BACKEND / "corpus"
INDEX_PATH = _BACKEND / "rag" / "index.pkl"


def _leer_archivos_md() -> list[dict]:
    """Lee recursivamente todos los .md del corpus. Retorna [{text, source}]."""
    documentos = []
    for ruta in sorted(CORPUS_PATH.rglob("*.md")):
        texto = ruta.read_text(encoding="utf-8")
        if texto.strip():
            documentos.append({"text": texto, "source": str(ruta)})
    return documentos


def _dividir_en_chunks(
    texto: str,
    fuente: str,
    tam_max: int = 700,
    solapamiento_chars: int = 100,
) -> list[dict]:
    """
    Divide el texto en chunks de hasta tam_max caracteres con solapamiento.
    Intenta cortar en límites de párrafo para no separar ideas.
    """
    parrafos = [p.strip() for p in texto.split("\n\n") if p.strip()]
    chunks = []
    chunk_actual: list[str] = []
    tamano_actual = 0

    for parrafo in parrafos:
        tam_parrafo = len(parrafo)

        if tamano_actual + tam_parrafo > tam_max and tamano_actual > 0:
            texto_chunk = "\n\n".join(chunk_actual)
            chunks.append({"text": texto_chunk, "source": fuente})

            # solapamiento: conservar los últimos párrafos que quepan en el límite
            overlap: list[str] = []
            overlap_size = 0
            for p in reversed(chunk_actual):
                if overlap_size + len(p) + 2 <= solapamiento_chars:
                    overlap.insert(0, p)
                    overlap_size += len(p) + 2
                else:
                    break
            chunk_actual = overlap
            tamano_actual = overlap_size

        chunk_actual.append(parrafo)
        tamano_actual += tam_parrafo + 2  # +2 por el "\n\n"

    if chunk_actual:
        chunks.append({"text": "\n\n".join(chunk_actual), "source": fuente})

    # si el archivo entero es pequeño y no generó chunks, guardarlo completo
    return chunks if chunks else [{"text": texto.strip(), "source": fuente}]


def build_index() -> dict:
    """
    Lee el corpus, divide en chunks, construye la matriz TF-IDF y guarda index.pkl.
    Retorna el índice como dict {chunks, vectorizador, matriz}.
    """
    documentos = _leer_archivos_md()
    if not documentos:
        raise FileNotFoundError(f"No se encontraron archivos .md en {CORPUS_PATH}")

    todos_chunks: list[dict] = []
    for doc in documentos:
        chunks = _dividir_en_chunks(doc["text"], doc["source"])
        todos_chunks.extend(chunks)

    textos = [c["text"] for c in todos_chunks]

    vectorizador = TfidfVectorizer(
        analyzer="word",
        ngram_range=(1, 2),       # unigramas y bigramas
        min_df=1,
        max_df=0.95,
        strip_accents="unicode",  # normaliza tildes para mejor matching
        sublinear_tf=True,        # tf = 1 + log(tf), reduce el efecto de términos frecuentes
    )
    matriz = vectorizador.fit_transform(textos)

    indice = {
        "chunks": todos_chunks,
        "vectorizador": vectorizador,
        "matriz": matriz,
    }

    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(INDEX_PATH, "wb") as f:
        pickle.dump(indice, f)

    print(f"Índice construido: {len(todos_chunks)} chunks de {len(documentos)} archivos.")
    return indice


def load_index() -> dict:
    """Carga el índice desde index.pkl. Lanza FileNotFoundError si no existe."""
    with open(INDEX_PATH, "rb") as f:
        return pickle.load(f)


if __name__ == "__main__":
    sys.path.insert(0, str(_BACKEND))
    build_index()
