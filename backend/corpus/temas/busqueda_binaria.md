# Tema: Búsqueda Binaria, Nivel: basico, Tipo: algoritmo

La búsqueda binaria encuentra un elemento (o propiedad) en un espacio **ordenado** descartando la mitad en cada paso. Complejidad: O(log n).

## Idea central

Si el arreglo está ordenado, compara el elemento del medio con el objetivo:
- Si son iguales → encontrado.
- Si el objetivo es menor → busca en la mitad izquierda.
- Si el objetivo es mayor → busca en la mitad derecha.

## Implementación clásica (buscar valor exacto)

```cpp
// Retorna el índice del valor buscado, o -1 si no existe
int busqueda_binaria(vector<int>& v, int objetivo) {
    int izq = 0, der = v.size() - 1;

    while (izq <= der) {
        int medio = izq + (der - izq) / 2; // evita overflow con (izq+der)/2

        if (v[medio] == objetivo) return medio;
        if (v[medio] < objetivo)  izq = medio + 1; // buscar en la derecha
        else                      der = medio - 1; // buscar en la izquierda
    }
    return -1; // no encontrado
}
```

**¿Por qué `izq + (der - izq) / 2` y no `(izq + der) / 2`?**
Porque `izq + der` puede desbordar un int si ambos son cercanos a INT_MAX.

## lower_bound y upper_bound (STL)

Para arreglos ordenados, la STL ofrece funciones ya implementadas:

```cpp
vector<int> v = {1, 2, 4, 4, 4, 7, 9};

// lower_bound: primer elemento >= objetivo
auto it = lower_bound(v.begin(), v.end(), 4);
int pos = it - v.begin(); // posición: 2

// upper_bound: primer elemento > objetivo
auto it2 = upper_bound(v.begin(), v.end(), 4);
int pos2 = it2 - v.begin(); // posición: 5

// Contar cuántas veces aparece un valor
int cantidad = upper_bound(v.begin(), v.end(), 4) - lower_bound(v.begin(), v.end(), 4); // 3
```

## Búsqueda binaria sobre la respuesta (patrón clave)

Este es el uso más potente en CP: en lugar de buscar en un arreglo, buscar en el **dominio de la respuesta** cuando la función tiene la propiedad de ser monótona (si x es posible, x-1 también lo es).

Patrón: "¿Cuál es el valor mínimo (o máximo) x tal que se cumple cierta condición?"

```cpp
// Ejemplo: ¿cuál es la raíz cuadrada entera de n? (mayor entero k tal que k² <= n)
long long raiz_entera(long long n) {
    long long izq = 0, der = 1e9; // rango posible de la respuesta

    while (izq < der) {
        long long medio = (izq + der + 1) / 2; // +1 para buscar el máximo
        if (medio * medio <= n) izq = medio;   // medio es viable → buscar mayor
        else                    der = medio - 1; // muy grande → buscar menor
    }
    return izq;
}
```

## Plantilla genérica para buscar el mínimo x que cumple una condición

```cpp
// Busca el menor x en [lo, hi] tal que condicion(x) == true
// Requisito: si condicion(x) es true, también lo es para todo y > x (monótona)
int buscar_minimo(int lo, int hi) {
    while (lo < hi) {
        int medio = lo + (hi - lo) / 2;
        if (condicion(medio)) hi = medio;   // puede ser la respuesta, buscar menor
        else                  lo = medio + 1; // no cumple, descartar mitad izquierda
    }
    return lo; // lo == hi es la respuesta
}
```

## Ejemplo completo: "Libros de Vasya"

Dado un arreglo de tiempos de lectura y un tiempo total T, ¿cuántos libros consecutivos puede leer?

```cpp
// Con búsqueda binaria sobre longitud de ventana + suma de prefijos
bool posible(vector<int>& prefijos, int longitud, int T) {
    int n = prefijos.size() - 1;
    for (int i = longitud; i <= n; i++) {
        int suma = prefijos[i] - prefijos[i - longitud];
        if (suma <= T) return true; // encontró una ventana válida
    }
    return false;
}
```

## Casos de uso en competencias

- Buscar un valor en un arreglo ordenado.
- Encontrar la primera posición donde se cumple una condición.
- Minimizar/maximizar un valor continuo o discreto con restricción.
- Combinado con problemas greedy o de validación para convertirlos en O(log n × verificación).
