import http from './http'
import type { Todo } from '../types'

// D9 只写封装，不调用；D10 联调时直接换掉 useTodos 里的本地逻辑即可
export const todoApi = {
  list: () => http.get<Todo[]>('/todos').then((res) => res.data),
  create: (title: string) =>
    http.post<Todo>('/todos', { title }).then((res) => res.data),
  update: (id: number, patch: Partial<Omit<Todo, 'id'>>) =>
    http.put<Todo>(`/todos/${id}`, patch).then((res) => res.data),
  remove: (id: number) => http.delete<void>(`/todos/${id}`).then((res) => res.data),
}
