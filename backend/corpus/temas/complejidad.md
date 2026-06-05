# Tema: Complejidad Algorítmica, Nivel: basico, Tipo: concepto

La complejidad algorítmica mide cuántos recursos (tiempo o memoria) consume un algoritmo en función del tamaño de su entrada n.

## ¿Qué es la notación Big O?

Big O describe el comportamiento del algoritmo en el **peor caso** cuando n crece. Ignoramos constantes y términos de menor orden porque para n grande solo importa el término dominante.

Ejemplo: un algoritmo que hace 3n² + 5n + 2 operaciones es O(n²).

## Tabla de complejidades comunes

| Complejidad | Nombre         | n = 10^6 viable | Ejemplo típico              |
|-------------|----------------|-----------------|-----------------------------|
| O(1)        | Constante      | Sí              | Acceso a arreglo v[i]       |
| O(log n)    | Logarítmica    | Sí              | Búsqueda binaria            |
| O(n)        | Lineal         | Sí              | Recorrer arreglo            |
| O(n log n)  | Linearítmica   | Sí              | sort() de STL               |
| O(n²)       | Cuadrática     | No (n ≤ 10^4)   | Dos loops anidados          |
| O(n³)       | Cúbica         | No (n ≤ 500)    | Tres loops anidados         |
| O(2^n)      | Exponencial    | No (n ≤ 20)     | Enumerar subconjuntos       |
| O(n!)       | Factorial      | No (n ≤ 10)     | Enumerar permutaciones      |

**Regla práctica:** Un juez típico de CP ejecuta ~10^8 operaciones simples por segundo. Si el TL es 1 segundo, tu algoritmo debe hacer a lo más ~10^8 operaciones.

## Cómo analizar la complejidad

**Un solo loop sobre n:**
```cpp
for (int i = 0; i < n; i++) {
    // operación O(1)
}
// Complejidad total: O(n)
```

**Dos loops anidados:**
```cpp
for (int i = 0; i < n; i++) {
    for (int j = 0; j < n; j++) {
        // operación O(1)
    }
}
// Complejidad total: O(n²)
```

**Loops con paso multiplicativo (loop logarítmico):**
```cpp
for (int i = 1; i <= n; i *= 2) {
    // operación O(1)
}
// Complejidad total: O(log n)  — i toma valores 1, 2, 4, 8, ..., n
```

**Dos loops secuenciales (no anidados):**
```cpp
for (int i = 0; i < n; i++) { /* O(n) */ }
for (int i = 0; i < m; i++) { /* O(m) */ }
// Complejidad total: O(n + m)
```

## Complejidad espacial

Similar al tiempo, pero mide la memoria usada. Un arreglo de n elementos usa O(n) espacio. Una matriz n×m usa O(n·m) espacio.

## Ejemplos prácticos en CP

```cpp
// CORRECTO para n = 10^6: O(n log n)
int n = 1000000;
vector<int> v(n);
sort(v.begin(), v.end()); // O(n log n) ≈ 2×10^7 operaciones → OK

// INCORRECTO para n = 10^6: O(n²)
for (int i = 0; i < n; i++) {
    for (int j = i+1; j < n; j++) {
        // 5×10^11 operaciones → TLE garantizado
    }
}
```

## Estimación rápida en competencias

Dado el límite de tiempo y n, elige la complejidad objetivo:
- n ≤ 10: O(n!) o O(2^n) — permutaciones o subconjuntos
- n ≤ 20: O(2^n) — bitmask o backtracking
- n ≤ 500: O(n³) — floyd-warshall, DP cúbico
- n ≤ 5000: O(n²) — DP cuadrático, dos loops
- n ≤ 10^6: O(n log n) o O(n) — sort + recorrido lineal
- n ≤ 10^8: O(n) — solo recorrido o matemáticas simples
