import { useState } from 'react'
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter'
import { vscDarkPlus } from 'react-syntax-highlighter/dist/esm/styles/prism'

const LANG_LABELS = {
  cpp: 'C++', c: 'C', python: 'Python', java: 'Java',
  javascript: 'JavaScript', bash: 'Bash', sql: 'SQL', text: 'Texto',
}

export default function CodeBlock({ language = 'cpp', children }) {
  const [copiado, setCopiado] = useState(false)
  const codigo = String(children).replace(/\n$/, '')
  const lang = language.toLowerCase()
  const label = LANG_LABELS[lang] ?? lang.toUpperCase()

  const copiar = async () => {
    try {
      await navigator.clipboard.writeText(codigo)
      setCopiado(true)
      setTimeout(() => setCopiado(false), 2000)
    } catch {
      /* fallback silencioso */
    }
  }

  return (
    <div
      style={{
        borderRadius: '8px',
        overflow: 'hidden',
        border: '1px solid #1e2d45',
        margin: '8px 0',
        backgroundColor: '#0d1117',
      }}
    >
      {/* Barra superior */}
      <div
        style={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          padding: '6px 12px',
          backgroundColor: '#161b27',
          borderBottom: '1px solid #1e2d45',
        }}
      >
        <span
          style={{
            fontSize: '11px',
            color: '#00cc6a',
            fontFamily: "'JetBrains Mono', monospace",
            fontWeight: 600,
            letterSpacing: '0.05em',
          }}
        >
          {label}
        </span>
        <button
          onClick={copiar}
          style={{
            background: copiado ? 'rgba(0,204,106,0.15)' : 'rgba(255,255,255,0.05)',
            border: copiado ? '1px solid rgba(0,204,106,0.4)' : '1px solid rgba(255,255,255,0.1)',
            color: copiado ? '#00cc6a' : '#94a3b8',
            borderRadius: '4px',
            padding: '2px 10px',
            fontSize: '11px',
            cursor: 'pointer',
            transition: 'all 0.15s',
            fontFamily: 'inherit',
          }}
        >
          {copiado ? '✓ Copiado' : 'Copiar'}
        </button>
      </div>

      {/* Código con highlighting */}
      <SyntaxHighlighter
        language={lang === 'text' ? 'plaintext' : lang}
        style={vscDarkPlus}
        customStyle={{
          margin: 0,
          padding: '14px 16px',
          fontSize: '13px',
          lineHeight: '1.55',
          backgroundColor: '#0d1117',
          fontFamily: "'JetBrains Mono', 'Fira Code', monospace",
        }}
        showLineNumbers={codigo.split('\n').length > 5}
        lineNumberStyle={{ color: '#2d4060', minWidth: '2.5em' }}
      >
        {codigo}
      </SyntaxHighlighter>
    </div>
  )
}
