"""
Extrae texto de PDFs y lo convierte en archivos .md del corpus.

Uso:
    cd backend
    python ingestion/pdf_loader.py          # procesa todos los PDFs en ingestion/pdfs/
    python ingestion/pdf_loader.py ruta.pdf # procesa un PDF específico
"""
import re
import sys
from pathlib import Path

try:
    import pdfplumber
except ImportError:
    pdfplumber = None  # opcional: solo necesario al ejecutar este módulo

_BACKEND = Path(__file__).parent.parent
PDFS_DIR = _BACKEND / "ingestion" / "pdfs"
CORPUS_DIR = _BACKEND / "corpus" / "temas"


def load_pdf(ruta: str) -> str:
    """Extrae y limpia el texto completo de un PDF página por página."""
    if pdfplumber is None:
        raise ImportError("Instala pdfplumber: pip install pdfplumber")

    paginas = []
    with pdfplumber.open(ruta) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text() or ""
            paginas.append(texto)

    texto_completo = "\n\n".join(paginas)
    return _limpiar_texto(texto_completo)


def _limpiar_texto(texto: str) -> str:
    """Elimina caracteres no imprimibles y normaliza espacios y saltos de línea."""
    texto = re.sub(r'\x00', '', texto)               # caracteres nulos
    texto = re.sub(r'[ \t]+', ' ', texto)            # espacios múltiples → uno
    texto = re.sub(r' +\n', '\n', texto)             # espacios antes de salto de línea
    texto = re.sub(r'\n{3,}', '\n\n', texto)         # más de dos saltos → dos
    return texto.strip()


def save_as_md(texto: str, nombre_archivo: str) -> Path:
    """Guarda el texto extraído como .md en backend/corpus/temas/."""
    CORPUS_DIR.mkdir(parents=True, exist_ok=True)
    destino = CORPUS_DIR / f"{nombre_archivo}.md"

    titulo = nombre_archivo.replace("_", " ").title()
    encabezado = (
        f"# Tema: {titulo}, Nivel: basico, Tipo: referencia\n\n"
        f"<!-- Generado automáticamente desde PDF -->\n\n"
    )
    destino.write_text(encabezado + texto, encoding="utf-8")
    return destino


def process_all_pdfs() -> list[Path]:
    """Procesa todos los PDFs en backend/ingestion/pdfs/ y los guarda como .md."""
    PDFS_DIR.mkdir(parents=True, exist_ok=True)

    pdfs = list(PDFS_DIR.glob("*.pdf"))
    if not pdfs:
        print(f"No se encontraron PDFs en {PDFS_DIR}")
        return []

    archivos_md = []
    for ruta_pdf in pdfs:
        print(f"Procesando: {ruta_pdf.name} ...", end=" ")
        try:
            texto = load_pdf(str(ruta_pdf))
            destino = save_as_md(texto, ruta_pdf.stem)
            archivos_md.append(destino)
            print(f"→ {destino.name}")
        except Exception as e:
            print(f"ERROR: {e}")

    return archivos_md


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ruta = sys.argv[1]
        texto = load_pdf(ruta)
        nombre = Path(ruta).stem
        destino = save_as_md(texto, nombre)
        print(f"Guardado en: {destino}")
    else:
        archivos = process_all_pdfs()
        print(f"\nTotal procesados: {len(archivos)}")
