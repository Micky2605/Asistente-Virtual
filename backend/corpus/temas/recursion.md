# Tema: Recursión y Backtracking, Nivel: basico, Tipo: algoritmo

La recursión es una técnica en la que una función se llama a sí misma para resolver una versión más pequeña del mismo problema.

## Estructura de una función recursiva

Toda función recursiva debe tener:
1. **Caso base:** condición que detiene la recursión (evita recursión infinita).
2. **Caso recursivo:** llama a la función con una entrada más pequeña.

```cpp
// Ejemplo: factorial de n
// factorial(0) = 1     (caso base)
// factorial(n) = n * factorial(n-1)   (caso recursivo)

int factorial(int n) {
    if (n == 0) return 1;          // caso base
    return n * factorial(n - 1);   // caso recursivo
}
```

## Árbol de llamadas

Para factorial(4), las llamadas forman una cadena:
```
factorial(4)
  → 4 * factorial(3)
       → 3 * factorial(2)
            → 2 * factorial(1)
                 → 1 * factorial(0) = 1
```

## Ejemplo: Fibonacci con memoización

La versión naive de Fibonacci tiene complejidad O(2^n) por llamadas repetidas.
Con memoización baja a O(n):

```cpp
map<int,int> memo; // tabla para guardar resultados ya calculados

int fib(int n) {
    if (n <= 1) return n;                  // caso base
    if (memo.count(n)) return memo[n];     // si ya fue calculado, retornar
    memo[n] = fib(n-1) + fib(n-2);        // calcular y guardar
    return memo[n];
}
```

## Backtracking básico

Backtracking es una búsqueda recursiva exhaustiva que prueba todas las opciones y **retrocede** cuando una rama no lleva a una solución válida.

Esquema general:
```cpp
void backtrack(estado_actual) {
    if (es_solucion(estado_actual)) {
        guardar_solucion();
        return;
    }
    for (cada opcion posible desde estado_actual) {
        if (es_valida(opcion)) {
            aplicar(opcion);
            backtrack(nuevo_estado);
            deshacer(opcion);    // retroceso (la parte clave del backtracking)
        }
    }
}
```

## Ejemplo: generar todos los subconjuntos de {1..n}

```cpp
int n = 3;
vector<int> subconjunto_actual;

void generar(int posicion) {
    // imprime el subconjunto actual en cada llamada
    cout << "{ ";
    for (int x : subconjunto_actual) cout << x << " ";
    cout << "}\n";

    for (int i = posicion; i <= n; i++) {
        subconjunto_actual.push_back(i);   // incluir i
        generar(i + 1);                    // explorar desde el siguiente
        subconjunto_actual.pop_back();     // excluir i (retroceso)
    }
}

// En main:
generar(1); // genera todos los 2^n subconjuntos
```

## Ejemplo: generar todas las permutaciones

```cpp
vector<int> v = {1, 2, 3};

void permutaciones(int inicio) {
    if (inicio == v.size()) {
        for (int x : v) cout << x << " ";
        cout << "\n";
        return;
    }
    for (int i = inicio; i < v.size(); i++) {
        swap(v[inicio], v[i]);          // elegir el i-ésimo elemento
        permutaciones(inicio + 1);      // permutar el resto
        swap(v[inicio], v[i]);          // retroceso: restaurar
    }
}
```

## Casos de uso en competencias

- **Generación exhaustiva:** subconjuntos, permutaciones, combinaciones para n pequeño (n ≤ 20).
- **Sudoku / N-Reinas:** búsqueda exhaustiva con podas.
- **Backtracking con poda:** antes de llamar recursivamente, verificar si la rama actual aún puede llevar a una solución válida para ahorrar tiempo.
- **Complejidad:** generalmente exponencial O(2^n) o O(n!) — solo viable para n ≤ 20 aproximadamente.

## Precaución: Stack Overflow

Cada llamada recursiva usa espacio en el stack. Con n muy grande, la recursión puede causar RE por stack overflow. Alternativa: convertir a DP iterativo (tabulation).
