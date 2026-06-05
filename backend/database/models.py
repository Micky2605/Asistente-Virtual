from dataclasses import dataclass
from typing import Optional

from .db import get_connection


@dataclass
class Problem:
    title: str
    level: str
    hints: str
    description: Optional[str] = None
    source: Optional[str] = None
    link: Optional[str] = None
    id: Optional[int] = None
    created_at: Optional[str] = None


def insert_problem(problem: Problem) -> int:
    with get_connection() as conn:
        cursor = conn.execute(
            """INSERT INTO problems (title, description, level, source, link, hints)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (problem.title, problem.description, problem.level,
             problem.source, problem.link, problem.hints),
        )
        conn.commit()
        return cursor.lastrowid


def get_problems_by_hint_and_level(hint: str, level: str) -> list[Problem]:
    """Busca por hint + nivel exacto."""
    with get_connection() as conn:
        filas = conn.execute(
            """SELECT * FROM problems
               WHERE hints LIKE ? AND level = ?
               ORDER BY id""",
            (f"%{hint}%", level),
        ).fetchall()
    return _filas_a_problemas(filas)


def get_problems_by_hint(hint: str, level: Optional[str] = None) -> list[Problem]:
    """
    Busca problemas por hint.
    Si level es None busca en todos los niveles; si se especifica, filtra por ese nivel.
    """
    query = "SELECT * FROM problems WHERE hints LIKE ?"
    params: list = [f"%{hint}%"]
    if level:
        query += " AND level = ?"
        params.append(level)
    query += " ORDER BY level, id LIMIT 10"
    with get_connection() as conn:
        filas = conn.execute(query, params).fetchall()
    return _filas_a_problemas(filas)


def get_problems_by_level(level: str, limit: int = 5) -> list[Problem]:
    """Retorna problemas de un nivel específico."""
    with get_connection() as conn:
        filas = conn.execute(
            "SELECT * FROM problems WHERE level = ? ORDER BY id LIMIT ?",
            (level, limit),
        ).fetchall()
    return _filas_a_problemas(filas)


def problem_exists(title: str) -> bool:
    with get_connection() as conn:
        fila = conn.execute(
            "SELECT 1 FROM problems WHERE title = ? LIMIT 1", (title,)
        ).fetchone()
    return fila is not None


def _filas_a_problemas(filas) -> list[Problem]:
    return [
        Problem(
            id=f["id"],
            title=f["title"],
            description=f["description"],
            level=f["level"],
            source=f["source"],
            link=f["link"],
            hints=f["hints"],
            created_at=f["created_at"],
        )
        for f in filas
    ]
