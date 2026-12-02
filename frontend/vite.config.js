import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// Serwer Vite przekazuje /api do backendu, więc przeglądarka widzi jedną domenę (docs/architecture.md, 4.2).
export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
  },
})
