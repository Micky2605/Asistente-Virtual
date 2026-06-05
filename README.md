# Asistente Virtual Basado en Inteligencia Artificial Para fortalecer el Aprendizaje de la Programación Competitiva

Sistema de asistente virtual educativo basado en inteligencia artificial,
desarrollado como trabajo de grado para la Carrera de Informática de la
**Universidad Mayor de San Andrés (UMSA)** — La Paz, Bolivia.

---

## Descripción

El asistente ayuda a estudiantes universitarios a aprender y practicar
**programación competitiva en C++** (nivel básico a intermedio). Utiliza
una arquitectura multiagente con CrewAI y GPT-4o Mini para responder
consultas, explicar algoritmos, revisar código y recomendar problemas.

### Capacidades principales

| Tipo de consulta | Qué hace el asistente |
|---|---|
| Conceptual | Explica algoritmos paso a paso con método socrático |
| Ejercicio | Da hints progresivos sin revelar la solución |
| Revisión de código | Detecta TLE, MLE, overflow y errores lógicos en C++ |
| Estrategia | Sugiere qué algoritmo aplicar a un problema y por qué |
| Recomendación | Busca problemas de práctica por tópico y nivel |

---

## Stack tecnológico

| Capa | Tecnología |
|---|---|
| Backend | Python 3.11 · FastAPI · CrewAI 1.14 |
| LLM | OpenAI GPT-4o Mini |
| RAG | TF-IDF (scikit-learn) + similitud coseno |
| Base de datos | SQLite (sqlite3) |
| Frontend | React 18 · Vite · Tailwind CSS |
| Búsqueda web | Serper API (opcional) |

---

## Requisitos previos

- **Python** 3.11 o superior
- **Node.js** 18 o superior (probado con v22)
- **API key de OpenAI** — obtener en [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- Git

---

## Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd asistente-cp
```

### 2. Configurar variables de entorno

Copiar el archivo de ejemplo y completar las API keys:

```bash
cp .env.example .env
```

Editar `.env` con tu editor y reemplazar los valores:

```env
OPENAI_API_KEY=sk-proj-...       # obligatorio
SERPER_API_KEY=...               # opcional (búsqueda web)
DATABASE_URL=backend/database/problems.db
CREWAI_TRACING_ENABLED=false
```

### 3. Instalar dependencias del backend

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate          # Linux / macOS
# venv\Scripts\activate           # Windows

# Instalar dependencias
pip install -r backend/requirements.txt
```

### 4. Inicializar la base de datos y el índice RAG

```bash
cd backend

# Poblar la base de datos con problemas iniciales
python database/seed_problems.py

# Construir el índice TF-IDF del corpus
python rag/indexer.py

cd ..
```

### 5. Instalar dependencias del frontend

```bash
cd frontend
npm install
cd ..
```

---

## Ejecución

Abrir **dos terminales** en la carpeta raíz del proyecto.

### Terminal 1 — Backend

```bash
source venv/bin/activate          # Linux / macOS
cd backend
uvicorn main:app --reload --port 8000
```

El backend queda disponible en `http://localhost:8000`.
Documentación automática en `http://localhost:8000/docs`.

### Terminal 2 — Frontend

```bash
cd frontend
npm run dev
```

El frontend queda disponible en `http://localhost:5173`.

---

## Estructura del proyecto

```
asistente-cp/
├── .env                        # Variables de entorno (NO subir a Git)
├── .env.example                # Plantilla de variables de entorno
├── backend/
│   ├── main.py                 # FastAPI app — endpoint POST /chat
│   ├── agents/
│   │   ├── __init__.py         # Configuración del LLM (GPT-4o Mini)
│   │   ├── crew.py             # Orquestador del pipeline multiagente
│   │   ├── classifier.py       # Clasifica el tipo de consulta
│   │   ├── tutor.py            # Explica conceptos paso a paso
│   │   ├── trainer.py          # Da hints progresivos por problema
│   │   ├── code_reviewer.py    # Revisa código C++
│   │   ├── strategist.py       # Sugiere algoritmos
│   │   ├── recommender.py      # Recomienda problemas de práctica
│   │   ├── pedagogical.py      # Refina la respuesta pedagógicamente
│   │   └── citation.py         # Adjunta fuentes del corpus
│   ├── rag/
│   │   ├── indexer.py          # Construye índice TF-IDF
│   │   └── retriever.py        # Búsqueda por similitud coseno
│   ├── database/
│   │   ├── db.py               # Conexión SQLite
│   │   ├── models.py           # Funciones CRUD
│   │   └── seed_problems.py    # Datos iniciales de problemas
│   ├── corpus/
│   │   ├── glosario.md         # Glosario de términos CP
│   │   └── temas/              # Archivos .md por tema
│   ├── ingestion/
│   │   └── pdf_loader.py       # Carga PDFs al corpus
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── App.jsx             # Layout principal (sidebar + chat)
    │   └── components/
    │       ├── Chat.jsx        # Interfaz de chat
    │       ├── Message.jsx     # Burbuja de mensaje con Markdown
    │       ├── CodeBlock.jsx   # Bloques de código con highlighting
    │       ├── ProblemList.jsx # Tarjetas de problemas recomendados
    │       └── TopicBadge.jsx  # Badges de tópicos algorítmicos
    └── package.json
```

---

## Pipeline de agentes

Cada mensaje del usuario sigue este flujo:

```
Mensaje del usuario
        │
        ▼
  [Clasificador]  →  detecta el tipo de consulta
        │
        ▼
  [RAG TF-IDF]    →  recupera contexto del corpus local
        │
        ▼
  [Agente especializado]  →  genera la respuesta
        │
        ▼
  [Revisor pedagógico]    →  mejora claridad y andamiaje
        │
        ▼
  [Citador]               →  adjunta fuentes del corpus
        │
        ▼
  Respuesta final al usuario
```

**Memoria conversacional:** los últimos 10 mensajes se pasan a cada agente
como contexto para mantener coherencia entre turnos (FIFO).

---

## Agregar PDFs al corpus

Colocar archivos `.pdf` en `backend/ingestion/pdfs/` y ejecutar:

```bash
cd backend
python ingestion/pdf_loader.py
python rag/indexer.py    # reconstruir el índice
```

---

## API REST

| Método | Endpoint | Descripción |
|---|---|---|
| `GET` | `/` | Health check — retorna `{"status": "ok"}` |
| `POST` | `/chat` | Envía un mensaje al asistente |

### Ejemplo de llamada a `/chat`

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "¿Qué es la búsqueda binaria?", "conversation_id": "sesion-1"}'
```

Respuesta:
```json
{
  "response": "Imaginemos que tienes una lista ordenada..."
}
```

---

## Temas del corpus

| Tema | Nivel | Archivo |
|---|---|---|
| C++ básico para CP | Básico | `cpp_basico.md` |
| Complejidad algorítmica (Big O) | Básico | `complejidad.md` |
| Recursión y backtracking | Básico | `recursion.md` |
| Búsqueda binaria | Básico | `busqueda_binaria.md` |
| Dos punteros y ventana deslizante | Intermedio | `dos_punteros.md` |
| Programación dinámica | Intermedio | `dp_basico.md` |
| BFS y DFS | Intermedio | `bfs_dfs.md` |
| Grafos y Dijkstra | Intermedio | `grafos_basico.md` |
| Geometría básica | Intermedio | `geometria_basica.md` |
| Glosario CP | Referencia | `glosario.md` |

---

## Solución de problemas frecuentes

**Error 429 — Too Many Requests**
La API de OpenAI tiene límites por minuto en el plan gratuito.
Espera unos segundos e intenta de nuevo.

**`ModuleNotFoundError` al iniciar el backend**
Asegurate de haber activado el entorno virtual:
```bash
source venv/bin/activate
```

**El frontend no se conecta al backend**
Verificar que el backend esté corriendo en el puerto 8000 y que
`API_URL` en `frontend/src/components/Chat.jsx` apunte a `http://localhost:8000`.

**El índice RAG no existe**
Ejecutar desde la carpeta `backend/`:
```bash
python rag/indexer.py
```

---

## Autor

Desarrollado por **Miguel Angel Quispe Mamani**
Carrera de Informática — UMSA, La Paz, Bolivia — 2025
