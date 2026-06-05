/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        cp: {
          bg:         '#0a0e1a',
          sidebar:    '#0d1421',
          surface:    '#111827',
          surface2:   '#141c2e',
          border:     '#1e2d45',
          green:      '#00cc6a',
          'green-dim':'#0a2b1a',
          blue:       '#0ea5e9',
          'blue-dim': '#0c2233',
          cyan:       '#22d3ee',
          text:       '#e2e8f0',
          muted:      '#64748b',
          dim:        '#2d4060',
        },
      },
      animation: {
        'bounce-dot': 'bounce 1s infinite',
      },
    },
  },
  plugins: [],
}
