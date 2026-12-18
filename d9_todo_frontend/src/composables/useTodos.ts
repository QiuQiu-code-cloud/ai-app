import { computed, ref, watch } from 'vue'
import type { Filter, Todo } from '../types'

const STORAGE_KEY = 'd9-todos'

function load(): Todo[] {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    return raw ? (JSON.parse(raw) as Todo[]) : []
  } catch {
    return []
  }
}

// D9 的 todo 数据源：localStorage 版
// D10 换后端时，只需把这里四个方法的实现改成调用 todoApi，页面不用动
export function useTodos() {
  const todos = ref<Todo[]>(load())
  const filter = ref<Filter>('all')
  let nextId = Math.max(0, ...todos.value.map((t) => t.id)) + 1

  // 深度监听 + 持久化：任何增删改都自动落 localStorage
  watch(
    todos,
    (value) => {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(value))
    },
    { deep: true },
  )

  const filtered = computed(() => {
    if (filter.value === 'active') return todos.value.filter((t) => !t.completed)
    if (filter.value === 'done') return todos.value.filter((t) => t.completed)
    return todos.value
  })

  const remaining = computed(() => todos.value.filter((t) => !t.completed).length)
  const total = computed(() => todos.value.length)

  function add(title: string) {
    const text = title.trim()
    if (!text) return
    todos.value.push({ id: nextId++, title: text, completed: false })
  }

  function toggle(id: number) {
    const target = todos.value.find((t) => t.id === id)
    if (target) target.completed = !target.completed
  }

  function remove(id: number) {
    todos.value = todos.value.filter((t) => t.id !== id)
  }

  function clearDone() {
    todos.value = todos.value.filter((t) => !t.completed)
  }

  return { todos, filter, filtered, remaining, total, add, toggle, remove, clearDone }
}
