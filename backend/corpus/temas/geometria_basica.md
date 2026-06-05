# Tema: Geometría Básica, Nivel: intermedio, Tipo: algoritmo

La geometría computacional aparece en problemas de CP que involucran puntos, segmentos, polígonos y distancias.

## Representación de puntos y vectores

```cpp
struct Punto {
    double x, y;

    // Suma y resta de vectores
    Punto operator+(const Punto& p) const { return {x + p.x, y + p.y}; }
    Punto operator-(const Punto& p) const { return {x - p.x, y - p.y}; }

    // Multiplicación por escalar
    Punto operator*(double t) const { return {x * t, y * t}; }
};
```

## Distancia entre dos puntos

```cpp
#include <cmath>

double distancia(Punto a, Punto b) {
    double dx = b.x - a.x;
    double dy = b.y - a.y;
    return sqrt(dx*dx + dy*dy);
}

// Distancia al cuadrado (evita sqrt, útil para comparar sin calcular raíz)
double dist2(Punto a, Punto b) {
    double dx = b.x - a.x, dy = b.y - a.y;
    return dx*dx + dy*dy;
}
```

## Producto punto (dot product)

El producto punto de dos vectores A = (ax, ay) y B = (bx, by) es:
**A · B = ax·bx + ay·by**

- Si A · B = 0 → los vectores son **perpendiculares**.
- Si A · B > 0 → el ángulo entre ellos es agudo.
- Si A · B < 0 → el ángulo entre ellos es obtuso.

```cpp
double producto_punto(Punto a, Punto b) {
    return a.x * b.x + a.y * b.y;
}
```

## Producto vectorial cruzado (cross product) en 2D

El producto cruz de A = (ax, ay) y B = (bx, by) es:
**A × B = ax·by - ay·bx**

- Si A × B > 0 → B está a la **izquierda** de A (giro antihorario).
- Si A × B < 0 → B está a la **derecha** de A (giro horario).
- Si A × B = 0 → A y B son **colineales** (paralelos).

```cpp
double producto_cruz(Punto a, Punto b) {
    return a.x * b.y - a.y * b.x;
}

// ¿Están los puntos P, Q, R en orden antihorario?
// cross(Q-P, R-P) > 0 → antihorario
// cross(Q-P, R-P) < 0 → horario
// cross(Q-P, R-P) = 0 → colineales
double orientacion(Punto p, Punto q, Punto r) {
    return producto_cruz(q - p, r - p);
}
```

## Área de un triángulo

Dados tres puntos A, B, C, el área del triángulo es:

```cpp
double area_triangulo(Punto a, Punto b, Punto c) {
    // La mitad del valor absoluto del producto cruz (b-a) × (c-a)
    return abs(producto_cruz(b - a, c - a)) / 2.0;
}
```

## Área de un polígono (fórmula del Shoelace)

Para un polígono con vértices v[0..n-1] dados en orden (horario o antihorario):

```cpp
double area_poligono(vector<Punto>& v) {
    int n = v.size();
    double area = 0;
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n; // índice siguiente (circular)
        area += v[i].x * v[j].y;
        area -= v[j].x * v[i].y;
    }
    return abs(area) / 2.0;
}
```

## Punto dentro de un polígono convexo

Para polígonos **convexos**, comprobar si todos los cruces tienen el mismo signo:

```cpp
bool punto_en_convexo(vector<Punto>& poligono, Punto p) {
    int n = poligono.size();
    for (int i = 0; i < n; i++) {
        Punto a = poligono[i], b = poligono[(i+1) % n];
        if (orientacion(a, b, p) < 0) return false; // p está a la derecha de la arista
    }
    return true; // p está a la izquierda de todas las aristas → dentro del polígono
}
```

## Punto dentro de un polígono arbitrario (Ray Casting)

Lanza un rayo horizontal hacia la derecha desde p y cuenta cuántas aristas cruza. Si el número es impar → el punto está dentro.

```cpp
bool punto_en_poligono(vector<Punto>& v, Punto p) {
    int n = v.size(), cruces = 0;
    for (int i = 0; i < n; i++) {
        Punto a = v[i], b = v[(i+1) % n];
        // verificar si la arista a-b cruza el rayo horizontal desde p
        if ((a.y <= p.y && b.y > p.y) || (b.y <= p.y && a.y > p.y)) {
            double t = (p.y - a.y) / (b.y - a.y); // parámetro de intersección
            if (p.x < a.x + t * (b.x - a.x))      // p está a la izquierda del cruce
                cruces++;
        }
    }
    return cruces % 2 == 1; // impar → dentro
}
```

## Casos de uso en competencias

- **Distancia mínima entre pares de puntos:** O(n log n) con divide y vencerás.
- **Convex Hull (cápsula convexa):** encontrar el polígono convexo mínimo que contiene todos los puntos.
- **Intersección de segmentos:** usar orientación para detectar cruces.
- **Precisión:** para coordenadas enteras usar long long y evitar punto flotante cuando sea posible.
- **Epsilon:** al comparar doubles, usar `abs(a - b) < EPS` con `EPS = 1e-9`.
