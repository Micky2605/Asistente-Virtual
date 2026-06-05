import { useState, useRef, useEffect } from 'react'
import Chat from './components/Chat'

/* ── Grupos de temas ordenados de menor a mayor dificultad ─────────────────── */
const GRUPOS_TEMAS = [
  {
    id: 'fundamentos',
    icono: '⚡',
    nombre: 'Fundamentos C++',
    color: '#00cc6a',
    temas: [
      { label: 'Tipos de datos',           insertar: 'tipos de datos en C++ (int, long long, double, char)' },
      { label: 'STL básico',               insertar: 'STL básico de C++ (vector, pair, sort, min, max)' },
      { label: 'E/S rápida (cin/cout)',     insertar: 'entrada y salida rápida con ios_base::sync_with_stdio' },
      { label: 'Complejidad Big O',         insertar: 'complejidad algorítmica Big O' },
      { label: 'Fuerza bruta',             insertar: 'fuerza bruta' },
      { label: 'Recursión',               insertar: 'recursión' },
      { label: 'Backtracking',            insertar: 'backtracking' },
      { label: 'Template para CP',        insertar: 'plantilla base para programación competitiva en C++' },
    ],
  },
  {
    id: 'matematicas',
    icono: '🔢',
    nombre: 'Matemáticas',
    color: '#f87171',
    temas: [
      { label: 'MCD y MCM',                insertar: 'MCD (máximo común divisor) y MCM con el algoritmo de Euclides' },
      { label: 'Números primos',           insertar: 'números primos y cómo verificar si un número es primo' },
      { label: 'Criba de Eratóstenes',     insertar: 'criba de Eratóstenes para encontrar primos hasta N' },
      { label: 'Aritmética modular',       insertar: 'aritmética modular (operaciones con módulo)' },
      { label: 'Potenciación rápida',      insertar: 'potenciación rápida (fast exponentiation) en C++' },
      { label: 'Combinatoria básica',      insertar: 'combinatoria: permutaciones y combinaciones' },
      { label: 'Factorización',            insertar: 'factorización de números en sus factores primos' },
    ],
  },
  {
    id: 'busqueda',
    icono: '🔍',
    nombre: 'Búsqueda Binaria',
    color: '#c084fc',
    temas: [
      { label: 'Búsqueda básica',               insertar: 'búsqueda binaria básica en arreglo ordenado' },
      { label: 'Lower / Upper bound',           insertar: 'lower_bound y upper_bound en C++ STL' },
      { label: 'En espacio de respuesta',       insertar: 'búsqueda binaria en el espacio de respuesta' },
      { label: 'Buscar primer true / false',    insertar: 'búsqueda binaria para encontrar el primer elemento que cumple una condición' },
    ],
  },
  {
    id: 'arreglos',
    icono: '📋',
    nombre: 'Técnicas de Arreglos',
    color: '#f472b6',
    temas: [
      { label: 'Dos punteros',              insertar: 'técnica de dos punteros' },
      { label: 'Ventana deslizante',        insertar: 'ventana deslizante (sliding window)' },
      { label: 'Sumas de prefijos 1D',      insertar: 'sumas de prefijos en 1D (prefix sums)' },
      { label: 'Sumas de prefijos 2D',      insertar: 'sumas de prefijos en 2D para consultas de submatriz' },
      { label: 'Kadane (max subarray)',     insertar: 'algoritmo de Kadane para el subarreglo de suma máxima' },
      { label: 'Ordenamiento por criterio',insertar: 'cómo ordenar con comparador personalizado en C++ (sort + lambda)' },
      { label: 'Búsqueda lineal',          insertar: 'búsqueda lineal y cuándo usarla' },
    ],
  },
  {
    id: 'cadenas',
    icono: '🔤',
    nombre: 'Cadenas (Strings)',
    color: '#818cf8',
    temas: [
      { label: 'Operaciones básicas',       insertar: 'operaciones básicas con strings en C++ (substr, find, compare)' },
      { label: 'Palíndromos',              insertar: 'cómo verificar y construir palíndromos' },
      { label: 'Hashing de cadenas',       insertar: 'hashing de cadenas para comparación eficiente' },
      { label: 'KMP (búsqueda de patrón)', insertar: 'algoritmo KMP para búsqueda de patrones en cadenas' },
      { label: 'Z-algorithm',              insertar: 'Z-algorithm para búsqueda de patrones' },
      { label: 'Manacher (palíndromos)',   insertar: 'algoritmo de Manacher para palíndromos más largos' },
    ],
  },
  {
    id: 'estructuras',
    icono: '🗂️',
    nombre: 'Estructuras de Datos',
    color: '#38bdf8',
    temas: [
      { label: 'Stack (pila)',             insertar: 'stack (pila) y sus aplicaciones en CP' },
      { label: 'Queue (cola)',             insertar: 'queue (cola) y sus aplicaciones en CP' },
      { label: 'Deque monotónico',         insertar: 'deque monotónico para mínimo/máximo en ventana' },
      { label: 'Priority Queue (heap)',    insertar: 'priority queue (heap) en C++ y sus usos' },
      { label: 'Set y Map',               insertar: 'set y map de C++ STL para búsqueda en O(log n)' },
      { label: 'Union-Find (DSU)',         insertar: 'Union-Find (Disjoint Set Union) con path compression' },
    ],
  },
  {
    id: 'dp',
    icono: '🧩',
    nombre: 'Programación Dinámica',
    color: '#60a5fa',
    temas: [
      { label: 'Memoización (top-down)',    insertar: 'DP top-down con memoización' },
      { label: 'Tabulation (bottom-up)',    insertar: 'DP bottom-up con tabulation' },
      { label: 'Fibonacci',               insertar: 'DP con el ejemplo de Fibonacci' },
      { label: 'Mochila 0/1',             insertar: 'mochila 0/1 con programación dinámica' },
      { label: 'Mochila completa',         insertar: 'mochila completa (unbounded knapsack) con DP' },
      { label: 'Coin Change',             insertar: 'Coin Change: mínimo de monedas con DP' },
      { label: 'LCS',                     insertar: 'Longest Common Subsequence (LCS) con DP' },
      { label: 'LIS',                     insertar: 'Longest Increasing Subsequence (LIS) con DP' },
      { label: 'DP en grilla',            insertar: 'DP en grilla 2D (caminos mínimos en matriz)' },
      { label: 'DP con bitmask',          insertar: 'DP con bitmask para subconjuntos' },
    ],
  },
  {
    id: 'grafos',
    icono: '🔀',
    nombre: 'Grafos',
    color: '#4ade80',
    temas: [
      { label: 'Representación (adj list)', insertar: 'representación de grafos con lista de adyacencia en C++' },
      { label: 'DFS',                      insertar: 'DFS (búsqueda en profundidad)' },
      { label: 'BFS',                      insertar: 'BFS (búsqueda en anchura)' },
      { label: 'Componentes conexas',      insertar: 'encontrar componentes conexas con DFS/BFS' },
      { label: 'Detección de ciclos',      insertar: 'detección de ciclos en grafos con DFS' },
      { label: 'Ordenamiento topológico',  insertar: 'ordenamiento topológico en grafos dirigidos acíclicos' },
      { label: 'Dijkstra',                 insertar: 'algoritmo de Dijkstra para camino más corto' },
      { label: 'Bellman-Ford',             insertar: 'algoritmo de Bellman-Ford para grafos con pesos negativos' },
      { label: 'Floyd-Warshall',           insertar: 'algoritmo de Floyd-Warshall para todos los pares' },
      { label: 'MST — Kruskal',            insertar: 'árbol de expansión mínima con Kruskal' },
      { label: 'MST — Prim',              insertar: 'árbol de expansión mínima con Prim' },
    ],
  },
  {
    id: 'arboles',
    icono: '🌳',
    nombre: 'Árboles',
    color: '#34d399',
    temas: [
      { label: 'Recorridos (pre/in/post)', insertar: 'recorridos de árboles: preorder, inorder y postorder' },
      { label: 'Árbol binario de búsqueda',insertar: 'árbol binario de búsqueda (BST)' },
      { label: 'LCA',                     insertar: 'Lowest Common Ancestor (LCA) en árboles' },
      { label: 'Segment Tree',            insertar: 'Segment Tree para consultas de rango' },
      { label: 'Fenwick Tree (BIT)',       insertar: 'Fenwick Tree (Binary Indexed Tree) para sumas de prefijo dinámicas' },
      { label: 'Árbol de Euler',           insertar: 'recorrido de Euler en árboles para convertir a array' },
    ],
  },
  {
    id: 'geometria',
    icono: '📐',
    nombre: 'Geometría Computacional',
    color: '#fb923c',
    temas: [
      { label: 'Producto punto y cruz',    insertar: 'producto punto y producto vectorial cruzado' },
      { label: 'Distancia euclidiana',     insertar: 'distancia euclidiana entre puntos' },
      { label: 'Área de triángulo',        insertar: 'área de triángulo con producto vectorial' },
      { label: 'Área de polígono',         insertar: 'área de polígono con la fórmula de Shoelace' },
      { label: 'Punto en polígono',        insertar: 'verificar si un punto está dentro de un polígono (ray casting)' },
      { label: 'Intersección de segmentos',insertar: 'cómo verificar si dos segmentos se intersectan' },
      { label: 'Convex Hull',             insertar: 'convex hull (cápsula convexa) con el algoritmo de Graham' },
    ],
  },
]

export default function App() {
  const [chatKey, setChatKey]         = useState(0)
  const [sidebarVisible, setSidebar]  = useState(() => window.innerWidth >= 768)
  const [gruposAbiertos, setGrupos]   = useState(new Set(['fundamentos']))
  const chatRef                       = useRef(null)

  /* En desktop siempre mostrar sidebar; en mobile respetar el estado */
  useEffect(() => {
    const onResize = () => {
      if (window.innerWidth >= 768) setSidebar(true)
    }
    window.addEventListener('resize', onResize)
    return () => window.removeEventListener('resize', onResize)
  }, [])

  const esMobile = () => window.innerWidth < 768

  /* Toggle de un grupo expandible */
  const toggleGrupo = (id) => {
    setGrupos(prev => {
      const next = new Set(prev)
      next.has(id) ? next.delete(id) : next.add(id)
      return next
    })
  }

  /* Inserta el texto del tema en el input del chat */
  const insertarTema = (insertar) => {
    chatRef.current?.insertarTexto(insertar)
    if (esMobile()) setSidebar(false)   // cierra sidebar en mobile al elegir un tema
  }

  /* Nueva conversación */
  const nuevaConversacion = () => {
    setChatKey(k => k + 1)
    if (esMobile()) setSidebar(false)
  }

  return (
    <div style={{ display: 'flex', height: '100vh', overflow: 'hidden', backgroundColor: '#0a0e1a' }}>

      {/* ── OVERLAY (mobile) — cierra sidebar al tocar fuera ───────────── */}
      {sidebarVisible && esMobile() && (
        <div
          onClick={() => setSidebar(false)}
          style={{
            position: 'fixed', inset: 0, zIndex: 99,
            backgroundColor: 'rgba(0,0,0,0.55)',
          }}
        />
      )}

      {/* ── SIDEBAR ──────────────────────────────────────────────────────── */}
      {sidebarVisible && (
        <aside style={{
          width: 260, minWidth: 260,
          backgroundColor: '#0d1421',
          borderRight: '1px solid #1e2d45',
          display: 'flex', flexDirection: 'column', overflow: 'hidden',
          /* En mobile: overlay flotante sobre el contenido */
          ...(esMobile() && {
            position: 'fixed', top: 0, left: 0,
            height: '100vh', zIndex: 100,
          }),
        }}>

          {/* Logo + botón nueva conversación */}
          <div style={{ padding: '16px 14px 12px', borderBottom: '1px solid #1e2d45' }}>
            <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: 12 }}>
              <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
                <div style={{
                  width: 34, height: 34, borderRadius: 10,
                  background: 'linear-gradient(135deg, #0a2b1a, #004d28)',
                  border: '1px solid rgba(0,204,106,0.4)',
                  display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 17,
                }}>⚡</div>
                <div>
                  <div style={{ color: '#00cc6a', fontWeight: 700, fontSize: 14 }}>Asistente CP</div>
                  <div style={{ color: '#2d4060', fontSize: 9, letterSpacing: '0.05em', textTransform: 'uppercase' }}>
                    UMSA · Informática
                  </div>
                </div>
              </div>
              {/* Botón cerrar (✕) en mobile */}
              {esMobile() && (
                <button
                  onClick={() => setSidebar(false)}
                  style={{
                    background: 'none', border: '1px solid #1e2d45', borderRadius: 6,
                    color: '#64748b', fontSize: 16, cursor: 'pointer',
                    width: 28, height: 28, display: 'flex', alignItems: 'center', justifyContent: 'center',
                  }}
                >✕</button>
              )}
            </div>

            <button
              onClick={nuevaConversacion}
              className="btn-primary"
              style={{ width: '100%', textAlign: 'left', display: 'flex', alignItems: 'center', gap: 6 }}
            >
              <span style={{ fontSize: 15 }}>＋</span> Nueva conversación
            </button>
          </div>

          {/* ── Lista de grupos de temas ──────────────────────────────── */}
          <div style={{ flex: 1, overflowY: 'auto', padding: '6px 6px', scrollbarWidth: 'thin' }}>
            <div style={{
              fontSize: 9, color: '#2d4060', letterSpacing: '0.12em',
              textTransform: 'uppercase', padding: '6px 8px 4px',
            }}>
              Temas · click para agregar al input
            </div>

            {GRUPOS_TEMAS.map(grupo => {
              const abierto = gruposAbiertos.has(grupo.id)
              return (
                <div key={grupo.id} style={{ marginBottom: 2 }}>
                  {/* Cabecera del grupo */}
                  <button
                    onClick={() => toggleGrupo(grupo.id)}
                    style={{
                      width: '100%', padding: '7px 10px', borderRadius: 6,
                      background: abierto ? `${grupo.color}12` : 'transparent',
                      border: abierto ? `1px solid ${grupo.color}30` : '1px solid transparent',
                      display: 'flex', alignItems: 'center', gap: 7,
                      cursor: 'pointer', textAlign: 'left', transition: 'background 0.1s',
                    }}
                  >
                    <span style={{ fontSize: 14, flexShrink: 0 }}>{grupo.icono}</span>
                    <span style={{
                      flex: 1, fontSize: 12, fontWeight: 600,
                      color: abierto ? grupo.color : '#94a3b8',
                      transition: 'color 0.1s',
                    }}>
                      {grupo.nombre}
                    </span>
                    <span style={{
                      fontSize: 10, color: abierto ? grupo.color : '#4a6080',
                      transition: 'transform 0.2s',
                      transform: abierto ? 'rotate(180deg)' : 'rotate(0deg)',
                      display: 'inline-block',
                    }}>▼</span>
                  </button>

                  {/* Subtemas */}
                  {abierto && (
                    <div style={{ paddingLeft: 12, paddingBottom: 4 }}>
                      {grupo.temas.map(tema => (
                        <button
                          key={tema.label}
                          onClick={() => insertarTema(tema.insertar)}
                          title={`Agregar "${tema.insertar}" al input`}
                          style={{
                            width: '100%', padding: '5px 10px', borderRadius: 5,
                            background: 'transparent',
                            border: '1px solid transparent',
                            color: '#64748b', fontSize: 12,
                            cursor: 'pointer', textAlign: 'left',
                            display: 'flex', alignItems: 'center', gap: 6,
                            transition: 'background 0.1s, color 0.1s, border-color 0.1s',
                            marginBottom: 1,
                          }}
                          onMouseOver={e => {
                            e.currentTarget.style.background = `${grupo.color}10`
                            e.currentTarget.style.color = grupo.color
                            e.currentTarget.style.borderColor = `${grupo.color}25`
                          }}
                          onMouseOut={e => {
                            e.currentTarget.style.background = 'transparent'
                            e.currentTarget.style.color = '#64748b'
                            e.currentTarget.style.borderColor = 'transparent'
                          }}
                        >
                          <span style={{ fontSize: 9, color: '#2d4060', flexShrink: 0 }}>▶</span>
                          {tema.label}
                        </button>
                      ))}
                    </div>
                  )}
                </div>
              )
            })}
          </div>

          {/* Footer */}
          <div style={{ padding: '10px 14px', borderTop: '1px solid #1e2d45' }}>
            <div style={{ fontSize: 10, color: '#1e2d45' }}>
              Powered by GPT-4o Mini · CrewAI · UMSA 2025
            </div>
          </div>
        </aside>
      )}

      {/* ── ÁREA PRINCIPAL ───────────────────────────────────────────────── */}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column', overflow: 'hidden' }}>
        {/*
          key={chatKey} → remonta <Chat> completamente al crear nueva conversación.
          onToggleSidebar → solo se pasa cuando el sidebar está oculto,
          para mostrar el botón ☰ en el header del chat.
        */}
        <Chat
          key={chatKey}
          ref={chatRef}
          onFirstMessage={undefined}
          onToggleSidebar={!sidebarVisible ? () => setSidebar(true) : undefined}
        />
      </div>
    </div>
  )
}
