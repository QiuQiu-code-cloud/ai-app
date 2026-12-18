import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// D9：本地 todo 列表页，不连后端。
// proxy 是为 D10 联调预留的：前端请求 /api/todos 会被转发到 http://127.0.0.1:8000/todos
export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
})
