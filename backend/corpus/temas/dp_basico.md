# Tema: Programación Dinámica (DP), Nivel: intermedio, Tipo: algoritmo

La programación dinámica resuelve problemas de optimización o conteo que tienen **subproblemas superpuestos** y **subestructura óptima**: la solución óptima se construye a partir de soluciones óptimas de subproblemas.

## ¿Cuándo usar DP?

- El problema pide el máximo, mínimo o cantidad de formas de hacer algo.
- Se puede expresar como: `dp[i]` = "respuesta para los primeros i elementos".
- Los subproblemas se repiten (la recursión ingenua recalcula lo mismo muchas veces).

## Enfoque 1: Memoización (Top-Down)

Recursión normal con una tabla para guardar resultados y no recalcularlos.

**Ejemplo: Fibonacci**

```cpp
const int MAXN = 1000;
long long memo[MAXN];
bool calculado[MAXN];

long long fib(int n) {
    if (n <= 1) return n;                      // caso base
    if (calculado[n]) return memo[n];          // ya calculado, retornar
    calculado[n] = true;
    memo[n] = fib(n-1) + fib(n-2);            // calcular y guardar
    return memo[n];
}
// Complejidad: O(n) tiempo y O(n) espacio
```

## Enfoque 2: Tabulation (Bottom-Up)

Llenar la tabla iterativamente desde los casos base. Sin recursión, sin riesgo de stack overflow.

**Ejemplo: Fibonacci**

```cpp
int n = 10;
vector<long long> dp(n+1);
dp[0] = 0;
dp[1] = 1;
for (int i = 2; i <= n; i++) {
    dp[i] = dp[i-1] + dp[i-2];  // cada estado depende de los anteriores
}
cout << dp[n]; // fib(10) = 55
```

## Ejemplo clásico: Problema de la mochila (Knapsack 0/1)

Dados n objetos con peso w[i] y valor v[i], y una mochila de capacidad W, maximiza el valor total sin exceder el peso.

```cpp
int n, W;
vector<int> peso, valor;

// dp[j] = máximo valor con capacidad j
vector<int> dp(W+1, 0);

for (int i = 0; i < n; i++) {
    // recorrer al revés para no usar el mismo objeto dos veces
    for (int j = W; j >= peso[i]; j--) {
        dp[j] = max(dp[j], dp[j - peso[i]] + valor[i]);
    }
}
cout << dp[W]; // respuesta
// Complejidad: O(n × W)
```

## Ejemplo: Número mínimo de monedas (Coin Change)

Dado un conjunto de denominaciones y un monto objetivo, ¿cuántas monedas como mínimo se necesitan?

```cpp
int monto = 11;
vector<int> monedas = {1, 5, 6, 9};
const int INF = 1e9;

vector<int> dp(monto+1, INF);
dp[0] = 0; // 0 monedas para monto 0

for (int i = 1; i <= monto; i++) {
    for (int c : monedas) {
        if (c <= i && dp[i-c] + 1 < dp[i]) {
            dp[i] = dp[i-c] + 1; // usar moneda c
        }
    }
}
cout << (dp[monto] == INF ? -1 : dp[monto]); // 2 (usando 5+6)
```

## Ejemplo: Subarreglo de suma máxima (Algoritmo de Kadane)

```cpp
vector<int> v = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
int max_suma = v[0];
int suma_actual = v[0];

for (int i = 1; i < v.size(); i++) {
    // ¿es mejor extender el subarreglo actual o empezar de nuevo en i?
    suma_actual = max(v[i], suma_actual + v[i]);
    max_suma = max(max_suma, suma_actual);
}
cout << max_suma; // 6 (subarreglo [4,-1,2,1])
// Complejidad: O(n)
```

## Cómo identificar el estado en DP

El estado dp[i] (o dp[i][j], etc.) debe capturar **toda la información necesaria** para resolver el subproblema sin necesitar más contexto. Preguntas guía:
1. ¿Qué parte del problema ya resolví? (índice i)
2. ¿Qué restricción llevo acumulada? (capacidad j, suma actual, etc.)
3. ¿Qué quiero optimizar? (máximo valor, mínimo costo, número de formas)

## Casos de uso en competencias

- Problemas de rutas en grillas (dp[i][j] = costo mínimo para llegar a (i,j)).
- Longest Increasing Subsequence (LIS): O(n log n) con búsqueda binaria.
- Longest Common Subsequence (LCS): O(n×m) con DP 2D.
- Problemas de intervalos: dp[i][j] sobre subsecuencias o subarreglos.
