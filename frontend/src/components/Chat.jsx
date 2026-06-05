import { useState, useRef, useEffect, forwardRef, useImperativeHandle } from 'react'
import axios from 'axios'
import Message from './Message'

const API_URL = 'http://localhost:8000'

const MENSAJE_BIENVENIDA = {
  id: 0,
  role: 'assistant',
  content:
    '¡Hola! Soy tu **asistente de programación competitiva** 🏆\n\n' +
    'Puedo ayudarte con:\n' +
    '- 📚 Explicar algoritmos y conceptos (DP, grafos, búsqueda binaria...)\n' +
    '- 🧩 Darte hints para resolver problemas\n' +
    '- 🔍 Revisar tu código C++ (TLE, MLE, overflow...)\n' +
    '- 💡 Sugerirte la estrategia para un problema\n' +
    '- 📝 Recomendarte problemas para practicar\n\n' +
    '¿Con qué empezamos?',
  timestamp: new Date().toISOString(),
}

function LoadingDots() {
  return (
    <div style={{
      display: 'flex', flexDirection: 'row', gap: '10px',
      alignItems: 'flex-start', maxWidth: '820px', width: '100%',
      margin: '0 auto', padding: '6px 0',
    }}>
      <div style={{
        width: 32, height: 32, borderRadius: '8px',
        backgroundColor: '#0a2b1a', border: '1px solid rgba(0,204,106,0.3)',
        display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontSize: 16, flexShrink: 0,
      }}>⚡</div>
      <div style={{
        backgroundColor: '#111827', border: '1px solid #1e2d45',
        borderRadius: '4px 12px 12px 12px',
        padding: '14px 18px', display: 'flex', gap: '6px', alignItems: 'center',
      }}>
        <span className="loading-dot" />
        <span className="loading-dot" />
        <span className="loading-dot" />
      </div>
    </div>
  )
}

/* forwardRef permite que App.jsx llame a insertarTexto() desde el sidebar */
const Chat = forwardRef(function Chat({ onFirstMessage, onToggleSidebar }, ref) {
  const [mensajes, setMensajes]   = useState([MENSAJE_BIENVENIDA])
  const [input, setInput]         = useState('')
  const [cargando, setCargando]   = useState(false)
  const bottomRef       = useRef(null)
  const textareaRef     = useRef(null)
  const conversationId  = useRef(`conv_${Date.now()}_${Math.random().toString(36).slice(2)}`)
  const esPrimerMensaje = useRef(true)

  /* Expone insertarTexto() para que el sidebar lo llame */
  useImperativeHandle(ref, () => ({
    insertarTexto: (texto) => {
      setInput(prev => prev.trim() ? `${prev.trim()} ${texto}` : texto)
      setTimeout(() => textareaRef.current?.focus(), 0)
    },
  }))

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [mensajes, cargando])

  useEffect(() => {
    const ta = textareaRef.current
    if (!ta) return
    ta.style.height = 'auto'
    ta.style.height = Math.min(ta.scrollHeight, 160) + 'px'
  }, [input])

  const enviar = async () => {
    const texto = input.trim()
    if (!texto || cargando) return

    const msgUsuario = {
      id: Date.now(), role: 'user',
      content: texto, timestamp: new Date().toISOString(),
    }
    setMensajes(prev => [...prev, msgUsuario])
    setInput('')
    setCargando(true)

    if (esPrimerMensaje.current) {
      esPrimerMensaje.current = false
      onFirstMessage?.(texto)
    }

    try {
      const { data } = await axios.post(`${API_URL}/chat`, {
        message: texto,
        conversation_id: conversationId.current,
      })
      setMensajes(prev => [...prev, {
        id: Date.now() + 1, role: 'assistant',
        content: data.response, timestamp: new Date().toISOString(),
      }])
    } catch (err) {
      const detalle = err.response?.data?.detail ?? 'Error al conectar con el servidor.'
      setMensajes(prev => [...prev, {
        id: Date.now() + 1, role: 'assistant',
        content: `⚠️ **Error:** ${detalle}\n\nAsegúrate de que el backend esté corriendo en \`localhost:8000\`.`,
        timestamp: new Date().toISOString(),
      }])
    } finally {
      setCargando(false)
    }
  }

  const manejarTecla = e => {
    if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); enviar() }
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', height: '100%', backgroundColor: '#0a0e1a' }}>
      {/* Header */}
      <div style={{
        padding: '12px 20px', borderBottom: '1px solid #1e2d45',
        backgroundColor: '#0d1421', display: 'flex', alignItems: 'center', gap: '10px',
      }}>
        {/* Botón ☰ — solo visible cuando el sidebar está oculto (mobile) */}
        {onToggleSidebar && (
          <button
            onClick={onToggleSidebar}
            title="Mostrar temas"
            style={{
              background: 'none', border: '1px solid #1e2d45', borderRadius: 6,
              color: '#64748b', fontSize: 16, cursor: 'pointer',
              width: 30, height: 30, display: 'flex', alignItems: 'center', justifyContent: 'center',
              flexShrink: 0,
            }}
          >☰</button>
        )}
        <div style={{
          width: 8, height: 8, borderRadius: '50%', backgroundColor: '#00cc6a',
          boxShadow: '0 0 8px rgba(0,204,106,0.6)', flexShrink: 0,
        }} />
        <span style={{ color: '#e2e8f0', fontWeight: 600, fontSize: '14px' }}>Asistente CP</span>
        <span style={{ color: '#4a6080', fontSize: '12px' }}>· Programación Competitiva en C++</span>
      </div>

      {/* Mensajes */}
      <div style={{
        flex: 1, overflowY: 'auto', padding: '20px 16px',
        display: 'flex', flexDirection: 'column', gap: '4px',
      }}>
        {mensajes.map(m => <Message key={m.id} mensaje={m} />)}
        {cargando && <LoadingDots />}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div style={{ padding: '12px 16px', borderTop: '1px solid #1e2d45', backgroundColor: '#0d1421' }}>
        <div style={{ maxWidth: '820px', margin: '0 auto', display: 'flex', gap: '10px', alignItems: 'flex-end' }}>
          <div style={{
            flex: 1, backgroundColor: '#141c2e', border: '1px solid #1e2d45',
            borderRadius: '10px', padding: '10px 14px',
            display: 'flex', alignItems: 'flex-end', gap: '8px', transition: 'border-color 0.15s',
          }}
            onFocus={e => e.currentTarget.style.borderColor = 'rgba(0,204,106,0.4)'}
            onBlur={e => e.currentTarget.style.borderColor = '#1e2d45'}
          >
            <textarea
              ref={textareaRef}
              value={input}
              onChange={e => setInput(e.target.value)}
              onKeyDown={manejarTecla}
              placeholder="Escribe tu consulta sobre CP… (Enter para enviar, Shift+Enter para nueva línea)"
              rows={1}
              style={{
                flex: 1, background: 'transparent', border: 'none', outline: 'none',
                color: '#e2e8f0', fontSize: '14px', resize: 'none',
                lineHeight: 1.6, fontFamily: 'inherit', maxHeight: '160px', overflowY: 'auto',
              }}
            />
          </div>
          <button
            onClick={enviar}
            disabled={!input.trim() || cargando}
            style={{
              width: 42, height: 42, borderRadius: '10px', flexShrink: 0,
              backgroundColor: input.trim() && !cargando ? 'rgba(0,204,106,0.15)' : 'rgba(255,255,255,0.04)',
              border: input.trim() && !cargando ? '1px solid rgba(0,204,106,0.4)' : '1px solid rgba(255,255,255,0.08)',
              color: input.trim() && !cargando ? '#00cc6a' : '#2d4060',
              cursor: input.trim() && !cargando ? 'pointer' : 'not-allowed',
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontSize: 18, transition: 'all 0.15s',
            }}
            title="Enviar (Enter)"
          >
            {cargando ? '⏳' : '▶'}
          </button>
        </div>
        <div style={{ maxWidth: '820px', margin: '6px auto 0', textAlign: 'right' }}>
          <span style={{ fontSize: '11px', color: '#2d4060' }}>
            Enter ↵ enviar · Shift+Enter nueva línea
          </span>
        </div>
      </div>
    </div>
  )
})

export default Chat
