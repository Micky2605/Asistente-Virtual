# Tema: Dos Punteros y Ventana Deslizante, Nivel: intermedio, Tipo: algoritmo

Las técnicas de dos punteros permiten resolver problemas de subarreglos en O(n) que con fuerza bruta serían O(n²).

## Variante 1: Punteros opuestos

Se usan cuando el arreglo está ordenado y buscamos un par que cumple cierta condición. Un puntero empieza al inicio (izq) y otro al final (der).

**Ejemplo: ¿Existe un par que sume exactamente objetivo?**

```cpp
// Precondición: v está ordenado
bool suma_par(vector<int>& v, int objetivo) {
    int izq = 0, der = v.size() - 1;

    while (izq < der) {
        int suma = v[izq] + v[der];
        if (suma == objetivo) return true;   // encontrado
        if (suma < objetivo)  izq++;         // suma muy pequeña → mover izquierda
        else                  der--;         // suma muy grande  → mover derecha
    }
    return false;
}
// Complejidad: O(n) — cada puntero se mueve a lo más n veces
```

## Variante 2: Ventana deslizante (punteros en la misma dirección)

Se usa para encontrar el subarreglo contiguo más largo (o más corto) que cumple una condición.

**Ejemplo: Subarreglo más largo con suma ≤ K**

```cpp
int ventana_maxima(vector<int>& v, int K) {
    int izq = 0, suma = 0, max_long = 0;

    for (int der = 0; der < v.size(); der++) {
        suma += v[der];                  // expandir ventana por la derecha

        while (suma > K) {               // si excede K, contraer por la izquierda
            suma -= v[izq];
            izq++;
        }

        max_long = max(max_long, der - izq + 1); // actualizar máximo
    }
    return max_long;
}
// Complejidad: O(n) — izq y der avanzan a lo más n veces cada uno
```

**Ejemplo: Número de subarreglos con suma exactamente K (ventana con conteo)**

```cpp
// Para sumas exactas es mejor usar sumas de prefijos + mapa
int subarreglos_suma_k(vector<int>& v, int k) {
    unordered_map<int,int> conteo;
    conteo[0] = 1;   // suma prefijo 0 aparece una vez (arreglo vacío)
    int suma = 0, resultado = 0;

    for (int x : v) {
        suma += x;
        resultado += conteo[suma - k]; // ¿existe un prefijo tal que v[i..j] = k?
        conteo[suma]++;
    }
    return resultado;
}
```

## Sumas de prefijos

Técnica complementaria: precalcular la suma acumulada para responder consultas de rango en O(1).

```cpp
int n = 5;
vector<int> v = {3, 1, 4, 1, 5};
vector<int> prefijo(n + 1, 0);

for (int i = 0; i < n; i++) {
    prefijo[i+1] = prefijo[i] + v[i]; // prefijo[i] = suma de v[0..i-1]
}

// Suma del subarreglo v[l..r] (inclusivo, 0-indexado):
int suma_rango = prefijo[r+1] - prefijo[l];

// Ejemplo: suma de v[1..3] = 1+4+1 = 6
int resultado = prefijo[4] - prefijo[1]; // 9 - 3 = 6
```

## Sumas de prefijos en 2D

```cpp
// prefijo2d[i][j] = suma de la submatriz (0,0) a (i-1,j-1)
vector<vector<int>> p(n+1, vector<int>(m+1, 0));
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++)
        p[i][j] = mat[i-1][j-1] + p[i-1][j] + p[i][j-1] - p[i-1][j-1];

// Suma de submatriz (r1,c1) a (r2,c2):
int suma = p[r2+1][c2+1] - p[r1][c2+1] - p[r2+1][c1] + p[r1][c1];
```

## Casos de uso en competencias

- **Dos punteros opuestos:** pares con suma/diferencia, triplets, etc. en arreglo ordenado.
- **Ventana deslizante:** subarreglo más largo/corto con condición sobre la suma o cantidad de elementos distintos.
- **Sumas de prefijos:** consultas de rango en O(1) tras O(n) de preprocesamiento. Útil también en 2D para submatrices.
- **Combinaciones:** ventana deslizante + mapa para condiciones más complejas.
