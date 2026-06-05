# Tema: C++ Básico para CP, Nivel: basico, Tipo: concepto

C++ es el lenguaje más usado en programación competitiva por su velocidad de ejecución y la potencia de su biblioteca estándar (STL).

## Plantilla base para competencias

```cpp
#include <bits/stdc++.h>   // incluye toda la STL en un solo encabezado
using namespace std;

int main() {
    ios_base::sync_with_stdio(false); // desactiva sincronización con printf
    cin.tie(NULL);                    // desvincula cin de cout (más rápido)

    // tu código aquí

    return 0;
}
```

Siempre usar `"\n"` en lugar de `endl` porque `endl` vacía el buffer y es mucho más lento.

## Tipos de datos

```cpp
int a = 2e9;          // entero 32 bits: hasta ~2.1×10^9 (sufre overflow si supera ese valor)
long long b = 9e18;   // entero 64 bits: hasta ~9.2×10^18 (usar cuando n puede ser > 10^9)
double c = 3.14159;   // punto flotante 64 bits (usar con precaución en comparaciones)
bool flag = true;     // true (1) o false (0)
char ch = 'A';        // carácter ASCII
string s = "hola";    // cadena de texto (objeto STL)
```

Truco: cuando hay multiplicaciones que pueden desbordar int, castear a long long:
```cpp
long long resultado = (long long)a * b;
```

## Vector — arreglo dinámico

```cpp
vector<int> v;             // vector vacío
vector<int> w(5, 0);       // vector de 5 elementos inicializados en 0

v.push_back(3);            // agregar al final: O(1) amortizado
v.push_back(1);
v.push_back(4);

int tam = v.size();        // número de elementos (retorna size_t, usar int si conviene)
int primero = v[0];        // acceso directo: O(1)

sort(v.begin(), v.end());  // ordenar ascendente: O(n log n)
reverse(v.begin(), v.end()); // invertir el vector

for (int x : v) {          // recorrer con for-each (solo lectura)
    cout << x << " ";
}
```

## Pair — par de valores

```cpp
pair<int, int> p = {3, 5};
cout << p.first;   // 3
cout << p.second;  // 5

// Los pares se comparan lexicográficamente: primero por .first, luego por .second
vector<pair<int,int>> pts = {{1, 4}, {2, 3}, {1, 2}};
sort(pts.begin(), pts.end()); // resultado: (1,2), (1,4), (2,3)

// Crear pairs con make_pair
auto q = make_pair(7, 8); // equivalente a {7, 8}
```

## Map y Set

```cpp
// MAP: diccionario ordenado clave → valor
map<string, int> frecuencia;
frecuencia["hola"]++;        // crea la clave si no existe (valor inicial 0)
frecuencia["hola"]++;
cout << frecuencia["hola"];  // imprime 2

// Verificar si una clave existe
if (frecuencia.count("hola")) cout << "existe";

// SET: conjunto ordenado sin duplicados
set<int> s = {3, 1, 4, 1, 5, 9, 2, 6};
// s = {1, 2, 3, 4, 5, 6, 9} (duplicados eliminados, ordenado)
s.insert(7);          // insertar
s.erase(3);           // eliminar
cout << s.count(4);   // 1 si existe, 0 si no
```

## Funciones útiles de la STL

```cpp
cout << max(3, 7);           // 7
cout << min(3, 7);           // 3
cout << abs(-5);             // 5

// Ordenar con comparador personalizado (descendente)
sort(v.begin(), v.end(), greater<int>());

// Búsqueda binaria en vector ordenado
bool encontrado = binary_search(v.begin(), v.end(), 4); // true/false

// lower_bound: primer elemento >= valor
auto it = lower_bound(v.begin(), v.end(), 4);
int pos = it - v.begin(); // posición como índice
```

## Casos de uso en competencias

- **Siempre usar long long** cuando los valores superan 2×10^9 o hay multiplicaciones grandes.
- **bits/stdc++.h** ahorra tiempo en la competencia (no disponible en todos los compiladores fuera de GCC).
- **unordered_map** es más rápido que map (O(1) vs O(log n)) pero sin orden garantizado.
- **priority_queue** es un max-heap por defecto; para min-heap: `priority_queue<int, vector<int>, greater<int>>`.
