"""
Ejecutar desde la carpeta backend/:
    python database/seed_problems.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from database.db import init_db
from database.models import Problem, insert_problem, problem_exists

PROBLEMAS_SEMILLA: list[Problem] = [
    # ── NIVEL FÁCIL ───────────────────────────────────────────────────────────
    Problem(
        title="Watermelon",
        description=(
            "Dado un entero W, determina si se puede dividir en dos enteros "
            "pares estrictamente positivos."
        ),
        level="facil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/4/A",
        hints="matematica,paridad",
    ),
    Problem(
        title="Way Too Long Words",
        description=(
            "Si una palabra tiene más de 10 letras, abrevia como "
            "primera_letra + cantidad_letras_internas + ultima_letra."
        ),
        level="facil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/71/A",
        hints="cadenas",
    ),
    Problem(
        title="Theatre Square",
        description=(
            "Cubre un rectángulo N×M con baldosas cuadradas de lado A "
            "(se pueden cortar). ¿Cuántas baldosas se necesitan?"
        ),
        level="facil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/1/A",
        hints="matematica,division_techo",
    ),
    Problem(
        title="Bit++",
        description=(
            "Dado un string de la forma X++ o --X, determina el valor "
            "final de X empezando en 0."
        ),
        level="facil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/282/A",
        hints="cadenas,condicionales",
    ),
    Problem(
        title="Helpful Maths",
        description=(
            "Dada una expresión con sumas de 1, 2 y 3, reescríbela "
            "con los sumandos en orden no decreciente."
        ),
        level="facil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/339/A",
        hints="cadenas,ordenamiento",
    ),
    # ── NIVEL MEDIO ──────────────────────────────────────────────────────────
    Problem(
        title="Books",
        description=(
            "Vasya tiene T segundos y N libros. Cada libro tarda t_i segundos. "
            "¿Cuántos libros consecutivos puede leer comenzando desde cualquier "
            "posición sin superar T?"
        ),
        level="medio",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/279/B",
        hints="dos_punteros,ventana_deslizante",
    ),
    Problem(
        title="Vasya and String",
        description=(
            "String de 'a' y 'b'. Con exactamente k cambios, maximiza el "
            "bloque contiguo de un mismo carácter."
        ),
        level="medio",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/676/C",
        hints="dos_punteros,cadenas,ventana_deslizante",
    ),
    Problem(
        title="New Year and Domino",
        description=(
            "Grilla N×M con fichas de dominó horizontales y verticales. "
            "Responde Q consultas: ¿cuántas fichas verticales caben en un "
            "subrectángulo?"
        ),
        level="medio",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/611/C",
        hints="dp,sumas_prefijas",
    ),
    Problem(
        title="Kefa and Park",
        description=(
            "Árbol con N nodos. Cada nodo puede tener gatos. Cuenta cuántas "
            "hojas son alcanzables desde la raíz sin pasar por un camino con "
            "más de m gatos consecutivos."
        ),
        level="medio",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/580/C",
        hints="bfs,dfs,grafos,arboles",
    ),
    Problem(
        title="Soldier and Bananas",
        description=(
            "Comprar K plátanos: el i-ésimo cuesta i monedas. El soldado "
            "tiene W monedas y puede pedir prestadas más a un costo fijo C "
            "por moneda. ¿Cuánto paga en total?"
        ),
        level="medio",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/546/C",
        hints="matematica,busqueda_binaria",
    ),
    # ── NIVEL DIFÍCIL ────────────────────────────────────────────────────────
    Problem(
        title="Dijkstra?",
        description=(
            "Grafo ponderado con N nodos y M aristas. Encuentra el camino "
            "más corto de 1 a N usando el algoritmo de Dijkstra."
        ),
        level="dificil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/20/C",
        hints="grafos,dijkstra,cola_prioridad",
    ),
    Problem(
        title="Potions (Hard Version)",
        description=(
            "Array de N pociones con valores (pueden ser negativos). Selecciona "
            "el máximo número de pociones de izquierda a derecha tal que la suma "
            "acumulada nunca sea negativa."
        ),
        level="dificil",
        source="Codeforces",
        link="https://codeforces.com/problemset/problem/1526/C",
        hints="dp,greedy,cola_prioridad",
    ),
]


def sembrar() -> None:
    init_db()
    insertados = 0
    omitidos = 0
    for problema in PROBLEMAS_SEMILLA:
        if problem_exists(problema.title):
            omitidos += 1
        else:
            insert_problem(problema)
            insertados += 1
    print(f"Seed completo: {insertados} insertados, {omitidos} omitidos (ya existían).")


if __name__ == "__main__":
    sembrar()
