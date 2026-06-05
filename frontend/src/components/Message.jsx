import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import CodeBlock from './CodeBlock'
import ProblemList from './ProblemList'

const BOT_AVATAR = (
  <div
    style={{
      width: 32, height: 32, borderRadius: '8px',
      backgroundColor: '#0a2b1a',
      border: '1px solid rgba(0,204,106,0.3)',
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontSize: 16, flexShrink: 0,
    }}
  >
    ⚡
  </div>
)

const USER_AVATAR = (
  <div
    style={{
      width: 32, height: 32, borderRadius: '8px',
      backgroundColor: '#0c2233',
      border: '1px solid rgba(14,165,233,0.3)',
      display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontSize: 16, flexShrink: 0,
    }}
  >
    👤
  </div>
)

function esListaDeProblemas(texto) {
  return (
    (texto.includes('problemas recomendados') || texto.includes('Aquí tienes problemas')) &&
    (texto.match(/\d+\. \*\*/g) ?? []).length >= 1
  )
}

function formatearHora(ts) {
  return new Date(ts).toLocaleTimeString('es-BO', { hour: '2-digit', minute: '2-digit' })
}

/* Componentes personalizados para react-markdown */
const markdownComponents = {
  code({ node, inline, className, children, ...props }) {
    const match = /language-(\w+)/.exec(className || '')
    if (!inline) {
      return (
        <CodeBlock language={match ? match[1] : 'cpp'}>
          {String(children).replace(/\n$/, '')}
        </CodeBlock>
      )
    }
    return (
      <code
        style={{
          background: '#1e2d45', color: '#7dd3fc',
          padding: '1px 5px', borderRadius: '4px',
          fontFamily: "'JetBrains Mono', monospace", fontSize: '12.5px',
        }}
        {...props}
      >
        {children}
      </code>
    )
  },
  /* Evita que react-markdown envuelva bloques de código en <p> extras */
  p({ children }) {
    return <p style={{ margin: '6px 0', lineHeight: 1.65 }}>{children}</p>
  },
  a({ href, children }) {
    return (
      <a href={href} target="_blank" rel="noopener noreferrer"
        style={{ color: '#60a5fa', textDecoration: 'underline', textUnderlineOffset: '3px' }}>
        {children}
      </a>
    )
  },
}

export default function Message({ mensaje }) {
  const esUsuario = mensaje.role === 'user'
  const esProblem  = !esUsuario && esListaDeProblemas(mensaje.content)
  const hora       = formatearHora(mensaje.timestamp)

  return (
    <div
      style={{
        display: 'flex',
        flexDirection: esUsuario ? 'row-reverse' : 'row',
        gap: '10px',
        alignItems: 'flex-start',
        maxWidth: '820px',
        width: '100%',
        margin: '0 auto',
        padding: '6px 0',
      }}
    >
      {/* Avatar */}
      {esUsuario ? USER_AVATAR : BOT_AVATAR}

      {/* Burbuja */}
      <div style={{ maxWidth: '75%', minWidth: 0 }}>
        <div
          style={{
            backgroundColor: esUsuario ? '#0c2233' : '#111827',
            border: esUsuario
              ? '1px solid rgba(14,165,233,0.2)'
              : '1px solid #1e2d45',
            borderRadius: esUsuario ? '12px 4px 12px 12px' : '4px 12px 12px 12px',
            padding: '10px 14px',
            color: '#e2e8f0',
            fontSize: '14px',
          }}
        >
          {esUsuario ? (
            <p style={{ margin: 0, lineHeight: 1.6, whiteSpace: 'pre-wrap' }}>
              {mensaje.content}
            </p>
          ) : esProblem ? (
            <ProblemList contenido={mensaje.content} />
          ) : (
            <div className="prose-cp">
              <ReactMarkdown
                remarkPlugins={[remarkGfm]}
                components={markdownComponents}
              >
                {mensaje.content}
              </ReactMarkdown>
            </div>
          )}
        </div>

        {/* Timestamp */}
        <div
          style={{
            fontSize: '11px',
            color: '#2d4060',
            marginTop: '3px',
            textAlign: esUsuario ? 'right' : 'left',
            paddingLeft: esUsuario ? 0 : '4px',
            paddingRight: esUsuario ? '4px' : 0,
          }}
        >
          {hora}
        </div>
      </div>
    </div>
  )
}
