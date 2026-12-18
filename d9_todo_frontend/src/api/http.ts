import axios, { AxiosError } from 'axios'

// axios 封装的三件事：统一 baseURL、统一超时、统一错误信息
const http = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? '/api',
  timeout: 10_000,
  headers: { 'Content-Type': 'application/json' },
})

// 请求拦截器：统一挂 token（D12 做登录后这里取 localStorage 里的 token）
http.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 响应拦截器：把后端的 detail 抽成可直接展示的错误消息
http.interceptors.response.use(
  (res) => res,
  (error: AxiosError<{ detail?: string | unknown[] }>) => {
    const detail = error.response?.data?.detail
    const message =
      typeof detail === 'string'
        ? detail
        : error.response
          ? `请求失败（${error.response.status}）`
          : '网络异常，请检查后端是否启动'
    return Promise.reject(new Error(message))
  },
)

export default http
