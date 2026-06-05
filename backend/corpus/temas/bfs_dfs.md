# Tema: BFS y DFS, Nivel: intermedio, Tipo: algoritmo

BFS y DFS son los dos recorridos fundamentales en grafos y árboles. Ambos visitan todos los nodos alcanzables desde un origen.

## Representación del grafo (lista de adyacencia)

```cpp
int n = 5; // número de nodos (0-indexado: 0 a 4)
vector<vector<int>> adj(n); // lista de adyacencia

// Agregar arista no dirigida entre u y v
auto agregar_arista = [&](int u, int v) {
    adj[u].push_back(v);
    adj[v].push_back(u);
};

agregar_arista(0, 1);
agregar_arista(0, 2);
agregar_arista(1, 3);
agregar_arista(2, 4);
```

## BFS — Breadth-First Search (búsqueda en anchura)

Explora el grafo **nivel por nivel**: primero todos los vecinos del origen, luego sus vecinos, etc. Usa una cola.

**Uso principal:** camino más corto (en número de aristas) en grafos sin pesos.

```cpp
vector<int> distancia(n, -1); // -1 significa no visitado

void bfs(int origen) {
    queue<int> cola;
    cola.push(origen);
    distancia[origen] = 0;

    while (!cola.empty()) {
        int u = cola.front();
        cola.pop();

        for (int v : adj[u]) {            // recorrer vecinos de u
            if (distancia[v] == -1) {     // si no fue visitado
                distancia[v] = distancia[u] + 1;
                cola.push(v);
            }
        }
    }
}

// Después de bfs(0): distancia[i] = longitud del camino más corto de 0 a i
```

## DFS — Depth-First Search (búsqueda en profundidad)

Explora el grafo **en profundidad**: sigue un camino hasta no poder avanzar, luego retrocede. Usa recursión (o una pila explícita).

**Usos principales:** detectar ciclos, componentes conexas, ordenamiento topológico, árboles generadores.

```cpp
vector<bool> visitado(n, false);

void dfs(int u) {
    visitado[u] = true;
    cout << u << " "; // procesar nodo

    for (int v : adj[u]) {
        if (!visitado[v]) {
            dfs(v); // explorar en profundidad
        }
    }
}
```

## Contar componentes conexas

```cpp
int componentes = 0;

for (int i = 0; i < n; i++) {
    if (!visitado[i]) {
        dfs(i);        // recorre toda la componente que contiene a i
        componentes++;
    }
}
cout << componentes;
```

## BFS en grillas (2D)

En problemas de laberintos o grillas, el grafo es implícito:

```cpp
int filas, cols;
vector<string> grilla; // '#' es pared, '.' es libre
int dx[] = {0, 0, 1, -1}; // movimientos: derecha, izquierda, abajo, arriba
int dy[] = {1, -1, 0, 0};

vector<vector<int>> dist(filas, vector<int>(cols, -1));

void bfs_grilla(int sf, int sc) { // (sf, sc) = celda inicial
    queue<pair<int,int>> cola;
    cola.push({sf, sc});
    dist[sf][sc] = 0;

    while (!cola.empty()) {
        auto [f, c] = cola.front();
        cola.pop();

        for (int d = 0; d < 4; d++) {
            int nf = f + dx[d], nc = c + dy[d]; // celda vecina
            if (nf >= 0 && nf < filas && nc >= 0 && nc < cols
                && grilla[nf][nc] != '#' && dist[nf][nc] == -1) {
                dist[nf][nc] = dist[f][c] + 1;
                cola.push({nf, nc});
            }
        }
    }
}
```

## Detección de ciclos con DFS

```cpp
// Para grafo no dirigido: si un vecino está visitado y NO es el padre, hay ciclo
bool tiene_ciclo = false;

void dfs_ciclo(int u, int padre) {
    visitado[u] = true;
    for (int v : adj[u]) {
        if (!visitado[v]) {
            dfs_ciclo(v, u);
        } else if (v != padre) {
            tiene_ciclo = true; // vecino ya visitado que no es el padre → ciclo
        }
    }
}
```

## Casos de uso en competencias

| Problema                              | Usar   |
|---------------------------------------|--------|
| Camino más corto (sin pesos)          | BFS    |
| Componentes conexas                   | DFS/BFS|
| Laberintos, distancias en grillas     | BFS    |
| Detección de ciclos                   | DFS    |
| Ordenamiento topológico               | DFS    |
| Flood fill (pintura de regiones)      | BFS/DFS|
| Árbol generador                       | DFS    |
