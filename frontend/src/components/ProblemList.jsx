import TopicBadge from './TopicBadge'

const NIVEL_CFG = {
  facil:   { color: '#4ade80', bg: '#0a2b1a', border: '#1a4d2d', label: 'Fácil' },
  medio:   { color: '#fbbf24', bg: '#2b1f0a', border: '#4d380a', label: 'Medio' },
  dificil: { color: '#f87171', bg: '#2b0a0a', border: '#4d1a1a', label: 'Difícil' },
}

function ProblemCard({ problema }) {
  const nivel = (problema.nivel || 'facil').toLowerCase()
  const cfg = NIVEL_CFG[nivel] ?? NIVEL_CFG.facil
  const hints = (problema.hints || '')
    .split(',')
    .map(h => h.trim())
    .filter(Boolean)

  return (
    <div
      style={{
        border: `1px solid ${cfg.border}`,
        borderRadius: '8px',
        padding: '12px 14px',
        backgroundColor: cfg.bg,
        marginBottom: '8px',
        transition: 'border-color 0.15s',
      }}
    >
      {/* Cabecera: título + badge de nivel */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', gap: '8px' }}>
        {problema.link ? (
          <a
            href={problema.link}
            target="_blank"
            rel="noopener noreferrer"
            style={{
              color: '#60a5fa',
              fontWeight: 600,
              fontSize: '14px',
              textDecoration: 'none',
              lineHeight: 1.3,
            }}
            onMouseOver={e => (e.target.style.textDecoration = 'underline')}
            onMouseOut={e => (e.target.style.textDecoration = 'none')}
          >
            {problema.titulo}
          </a>
        ) : (
          <span style={{ color: '#e2e8f0', fontWeight: 600, fontSize: '14px' }}>
            {problema.titulo}
          </span>
        )}

        <span
          style={{
            backgroundColor: cfg.bg,
            color: cfg.color,
            border: `1px solid ${cfg.border}`,
            padding: '2px 9px',
            borderRadius: '4px',
            fontSize: '11px',
            fontWeight: 700,
            whiteSpace: 'nowrap',
            letterSpacing: '0.04em',
          }}
        >
          {cfg.label}
        </span>
      </div>

      {/* Tópicos */}
      {hints.length > 0 && (
        <div style={{ display: 'flex', gap: '4px', flexWrap: 'wrap', marginTop: '7px' }}>
          {hints.map(h => <TopicBadge key={h} topico={h} />)}
        </div>
      )}

      {/* Descripción breve */}
      {problema.descripcion && (
        <p style={{ marginTop: '6px', fontSize: '12px', color: '#94a3b8', lineHeight: 1.4 }}>
          {problema.descripcion}
        </p>
      )}

      {/* Fuente */}
      {problema.fuente && (
        <div style={{ marginTop: '5px', fontSize: '11px', color: '#4a6080' }}>
          📌 {problema.fuente}
        </div>
      )}
    </div>
  )
}

/** Intenta parsear texto markdown con lista de problemas numerada. */
function parsearProblemas(texto) {
  const problemas = []
  const bloques = texto.split(/(?=\n\d+\. \*\*)/)

  for (const bloque of bloques) {
    const titulo = bloque.match(/\d+\. \*\*([^*\n]+)\*\*/)?.[1]
    if (!titulo) continue

    const nivel = bloque.match(/[-–]\s*Nivel:\s*(\w+)/i)?.[1] ?? 'facil'
    const hints = bloque.match(/[-–]\s*Tópicos:\s*([^\n]+)/i)?.[1] ?? ''
    const linkMd = bloque.match(/\[([^\]]+)\]\((https?:[^)]+)\)/)
    const link   = linkMd?.[2] ?? ''
    const fuente = bloque.match(/[-–]\s*(?:Fuente|Source):\s*([^\n]+)/i)?.[1]
      ?? (link.includes('codeforces') ? 'Codeforces' : link.includes('spoj') ? 'SPOJ' : '')
    const descripcion = bloque.match(/[-–]\s*Descripción[^:]*:\s*([^\n]+)/i)?.[1] ?? ''

    problemas.push({ titulo: titulo.trim(), nivel, hints, link, fuente, descripcion })
  }
  return problemas
}

export default function ProblemList({ contenido }) {
  const problemas = parsearProblemas(contenido)
  if (problemas.length === 0) return null

  return (
    <div style={{ marginTop: '8px' }}>
      <div
        style={{
          fontSize: '11px',
          color: '#00cc6a',
          fontFamily: "'JetBrains Mono', monospace",
          marginBottom: '10px',
          letterSpacing: '0.08em',
          textTransform: 'uppercase',
        }}
      >
        ▶ {problemas.length} Problema{problemas.length !== 1 ? 's' : ''} encontrado{problemas.length !== 1 ? 's' : ''}
      </div>
      {problemas.map((p, i) => (
        <ProblemCard key={i} problema={p} />
      ))}
    </div>
  )
}
