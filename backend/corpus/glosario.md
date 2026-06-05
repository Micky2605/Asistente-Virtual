# Tema: Glosario, Nivel: basico, Tipo: referencia

Referencia rápida de términos usados en programación competitiva (CP).

## Veredictos del juez en línea

- **AC (Accepted):** Tu solución es correcta. Pasó todos los casos de prueba.
- **WA (Wrong Answer):** Respuesta incorrecta en al menos un caso de prueba.
- **TLE (Time Limit Exceeded):** El código excedió el tiempo límite. Necesita optimización.
- **MLE (Memory Limit Exceeded):** Se usó más memoria de la permitida.
- **RE (Runtime Error):** El programa terminó de forma anormal (división entre cero, acceso fuera del arreglo, stack overflow).
- **CE (Compilation Error):** El código no compila correctamente.

## Complejidad algorítmica

- **Complejidad temporal:** Medida de cuántas operaciones realiza un algoritmo en función del tamaño de entrada n.
- **Big O (notación O):** Describe el comportamiento en el peor caso.
- **O(1):** Constante. No depende de n. Ejemplo: acceder a v[i].
- **O(log n):** Logarítmico. Ejemplo: búsqueda binaria.
- **O(n):** Lineal. Ejemplo: recorrer un arreglo.
- **O(n log n):** Ejemplo: sort() de la STL, mergesort.
- **O(n²):** Cuadrático. Ejemplo: dos bucles anidados sobre n.
- **O(2^n):** Exponencial. Ejemplo: enumerar todos los subconjuntos.
- **Regla práctica:** Un juez típico ejecuta ~10^8 operaciones simples por segundo.

## Técnicas algorítmicas

- **Fuerza bruta:** Probar todas las posibilidades. Siempre correcto, pero lento para n grande.
- **Greedy (voraz):** Tomar la decisión localmente óptima en cada paso esperando un resultado global óptimo.
- **DP (Programación Dinámica):** Dividir el problema en subproblemas que se superponen, resolver cada uno una sola vez y guardar el resultado.
- **Divide y vencerás:** Dividir el problema en subproblemas independientes, resolver recursivamente y combinar.
- **Backtracking:** Búsqueda exhaustiva con poda: explorar una rama y retroceder cuando ya no es viable.
- **Búsqueda binaria:** Buscar en un espacio ordenado descartando la mitad en cada paso. O(log n).
- **Dos punteros:** Usar dos índices que avanzan según condiciones para evitar loops cuadráticos.
- **Ventana deslizante:** Subtipo de dos punteros para subarreglos o subcadenas contiguas.
- **Memoización:** DP top-down: guardar resultados de subproblemas en una tabla (memo).
- **Tabulation:** DP bottom-up: llenar la tabla de forma iterativa desde los casos base.

## Estructuras de datos STL de C++

- **vector<T>:** Arreglo dinámico. push_back en O(1) amortizado, acceso en O(1).
- **pair<A,B>:** Par de dos valores accesibles con .first y .second.
- **set<T>:** Conjunto ordenado sin duplicados. Inserción y búsqueda en O(log n).
- **map<K,V>:** Diccionario clave-valor ordenado. Acceso en O(log n).
- **unordered_map<K,V>:** Diccionario con tabla hash. Acceso en O(1) promedio.
- **queue<T>:** Cola FIFO. Usada en BFS.
- **stack<T>:** Pila LIFO. Usada en DFS iterativo.
- **priority_queue<T>:** Cola de prioridad (max-heap por defecto). Usada en Dijkstra.

## Grafos

- **Grafo:** Conjunto de nodos (vértices) conectados por aristas.
- **Grafo dirigido:** Las aristas tienen dirección (A → B).
- **Grafo no dirigido:** Las aristas son bidireccionales.
- **Grafo ponderado:** Las aristas tienen peso o costo.
- **Árbol:** Grafo conexo acíclico con N nodos y N-1 aristas.
- **BFS (Breadth-First Search):** Recorrido por niveles usando cola. Encuentra camino más corto en grafos sin pesos.
- **DFS (Depth-First Search):** Recorrido en profundidad. Usa recursión o pila.
- **Dijkstra:** Algoritmo de camino más corto con pesos positivos. Usa priority_queue.
