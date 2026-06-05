const TOPICO_CONFIG = {
  dp:               { bg: '#1e3a5f', text: '#60a5fa', label: 'DP' },
  sumas_prefijas:   { bg: '#1a2d4a', text: '#7dd3fc', label: 'Prefijos' },
  grafos:           { bg: '#1a3d2b', text: '#4ade80', label: 'Grafos' },
  dijkstra:         { bg: '#1a3d2b', text: '#34d399', label: 'Dijkstra' },
  bfs:              { bg: '#0f3038', text: '#2dd4bf', label: 'BFS' },
  dfs:              { bg: '#0f3038', text: '#5eead4', label: 'DFS' },
  arboles:          { bg: '#1a3a28', text: '#86efac', label: 'Árboles' },
  busqueda_binaria: { bg: '#2d1a3d', text: '#c084fc', label: 'Búsq. Binaria' },
  busqueda:         { bg: '#2d1a3d', text: '#c084fc', label: 'Búsqueda' },
  dos_punteros:     { bg: '#3d1a2d', text: '#f472b6', label: 'Dos Punteros' },
  ventana_deslizante:{ bg: '#3d1a2d', text: '#fb7185', label: 'Ventana' },
  greedy:           { bg: '#3d2d0a', text: '#fbbf24', label: 'Greedy' },
  matematica:       { bg: '#3d1a1a', text: '#f87171', label: 'Matemática' },
  paridad:          { bg: '#3d1a1a', text: '#fca5a5', label: 'Paridad' },
  division_techo:   { bg: '#1a1a2d', text: '#a5b4fc', label: 'Div.Techo' },
  cadenas:          { bg: '#1e2a3d', text: '#818cf8', label: 'Cadenas' },
  ordenamiento:     { bg: '#1a2d1a', text: '#86efac', label: 'Ordenamiento' },
  recursion:        { bg: '#0f2d3d', text: '#38bdf8', label: 'Recursión' },
  backtracking:     { bg: '#0f2d3d', text: '#7dd3fc', label: 'Backtracking' },
  geometria:        { bg: '#3d1f0a', text: '#fb923c', label: 'Geometría' },
  cola_prioridad:   { bg: '#2a1a3d', text: '#d8b4fe', label: 'Cola Prior.' },
  general:          { bg: '#1e2d3d', text: '#94a3b8', label: 'General' },
}

export default function TopicBadge({ topico }) {
  const key = topico.toLowerCase().trim().replace(/ /g, '_')
  const cfg = TOPICO_CONFIG[key] ?? { bg: '#1e2d3d', text: '#94a3b8', label: topico }

  return (
    <span
      style={{
        backgroundColor: cfg.bg,
        color: cfg.text,
        padding: '2px 7px',
        borderRadius: '4px',
        fontSize: '11px',
        fontFamily: "'JetBrains Mono', monospace",
        fontWeight: 500,
        letterSpacing: '0.02em',
        whiteSpace: 'nowrap',
      }}
    >
      {cfg.label}
    </span>
  )
}
