# Tema: Grafos Básicos y Dijkstra, Nivel: intermedio, Tipo: algoritmo

Un grafo G = (V, E) es una colección de vértices (nodos) V conectados por aristas E. Es la estructura de datos más usada para modelar redes, mapas y relaciones.

## Tipos de grafos

- **No dirigido:** la arista (u, v) implica que se puede ir de u a v y de v a u.
- **Dirigido (dígrafo):** la arista (u, v) solo permite ir de u a v.
- **Ponderado:** cada arista tiene un peso (distancia, costo, tiempo).
- **Conexo:** existe un camino entre cualquier par de nodos.
- **Acíclico:** no contiene ciclos.
- **Árbol:** grafo conexo acíclico (N nodos, N-1 aristas).

## Representación 1: Lista de adyacencia (recomendada)

Eficiente en espacio O(V + E). Ideal para grafos dispersos (pocas aristas).

```cpp
int n = 5; // número de nodos (1-indexado aquí: nodos 1..5)
vector<pair<int,int>> adj[6]; // adj[u] = lista de (vecino, peso)

// Agregar arista dirigida u → v con peso w
auto agregar = [&](int u, int v, int w) {
    adj[u].push_back({v, w});
    // para no dirigido, también:
    // adj[v].push_back({u, w});
};

agregar(1, 2, 4);
agregar(1, 3, 2);
agregar(2, 4, 5);
agregar(3, 4, 1);
```

## Representación 2: Matriz de adyacencia

Eficiente para acceso O(1). Usa O(V²) de memoria. Solo para grafos densos o V pequeño.

```cpp
const int INF = 1e9;
int mat[1001][1001]; // inicializar todo con INF, mat[i][i] = 0

mat[1][2] = 4; // hay arista de 1 a 2 con peso 4
mat[1][3] = 2;
```

## Algoritmo de Dijkstra (camino más corto con pesos positivos)

Dijkstra encuentra la distancia mínima desde un nodo origen a todos los demás en un grafo con pesos **no negativos**.

**Idea:** usar una cola de prioridad (min-heap) para siempre expandir el nodo con distancia mínima conocida.

```cpp
const int INF = 1e9;

vector<int> dijkstra(int origen, int n, vector<pair<int,int>> adj[]) {
    vector<int> dist(n+1, INF);  // distancias desde el origen
    dist[origen] = 0;

    // priority_queue de (distancia, nodo) — min-heap (menor primero)
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<>> pq;
    pq.push({0, origen}); // (distancia, nodo)

    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();

        if (d > dist[u]) continue; // ya encontramos un camino más corto antes

        for (auto [v, w] : adj[u]) {        // recorrer vecinos de u
            if (dist[u] + w < dist[v]) {    // relajar arista
                dist[v] = dist[u] + w;
                pq.push({dist[v], v});
            }
        }
    }
    return dist;
}
```

**Complejidad:** O((V + E) log V) con lista de adyacencia + priority_queue.

## Ejemplo completo de uso

```cpp
int main() {
    int n, m; // n nodos, m aristas
    cin >> n >> m;

    vector<pair<int,int>> adj[n+1];

    for (int i = 0; i < m; i++) {
        int u, v, w;
        cin >> u >> v >> w;
        adj[u].push_back({v, w}); // grafo dirigido
    }

    vector<int> dist = dijkstra(1, n, adj); // distancias desde nodo 1

    for (int i = 1; i <= n; i++) {
        if (dist[i] == 1e9) cout << "INALCANZABLE\n";
        else cout << "dist[" << i << "] = " << dist[i] << "\n";
    }
    return 0;
}
```

## Reconstruir el camino mínimo

```cpp
vector<int> padre(n+1, -1); // guardar el nodo anterior en el camino óptimo

// Dentro de Dijkstra, al relajar:
if (dist[u] + w < dist[v]) {
    dist[v] = dist[u] + w;
    padre[v] = u; // el predecesor de v en el camino más corto es u
    pq.push({dist[v], v});
}

// Reconstruir camino de origen a destino:
vector<int> camino;
for (int v = destino; v != -1; v = padre[v]) {
    camino.push_back(v);
}
reverse(camino.begin(), camino.end()); // origen → destino
```

## Casos de uso en competencias

- **Dijkstra:** camino más corto en mapas con distancias positivas.
- **BFS:** camino más corto en grafos sin pesos (equivale a Dijkstra con todos los pesos = 1).
- **Bellman-Ford:** camino más corto con pesos negativos (O(VE)).
- **Floyd-Warshall:** camino más corto entre todos los pares (O(V³), para V ≤ 500).

## Pitfalls (errores comunes)

- Olvidar `if (d > dist[u]) continue;` — sin esto, el algoritmo es correcto pero mucho más lento.
- Usar int para distancias cuando los pesos son grandes (desbordamiento). Usar long long si suma de pesos puede superar 2×10^9.
- Dijkstra **no funciona** con pesos negativos. Para ese caso: Bellman-Ford.
