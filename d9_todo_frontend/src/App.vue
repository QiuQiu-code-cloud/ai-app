<script setup lang="ts">
import { ref } from 'vue'
import TodoItem from './components/TodoItem.vue'
import { useTodos } from './composables/useTodos'
import type { Filter } from './types'

const { filter, filtered, remaining, total, add, toggle, remove, clearDone } = useTodos()

const draft = ref('')
const filters: { key: Filter; label: string }[] = [
  { key: 'all', label: '全部' },
  { key: 'active', label: '未完成' },
  { key: 'done', label: '已完成' },
]

function submit() {
  add(draft.value)
  draft.value = ''
}
</script>

<template>
  <main class="page">
    <h1>D9 · 本地 TODO</h1>
    <p class="hint">ref / computed / watch + localStorage，刷新不丢数据</p>

    <form class="row" @submit.prevent="submit">
      <input v-model="draft" placeholder="今天要做什么？" />
      <button type="submit">添加</button>
    </form>

    <div class="row filters">
      <button
        v-for="item in filters"
        :key="item.key"
        :class="{ active: filter === item.key }"
        type="button"
        @click="filter = item.key"
      >
        {{ item.label }}
      </button>
      <span class="spacer" />
      <small>共 {{ total }} 条 · 待办 {{ remaining }} 条</small>
    </div>

    <ul class="list">
      <TodoItem
        v-for="todo in filtered"
        :key="todo.id"
        :todo="todo"
        @toggle="toggle"
        @remove="remove"
      />
      <li v-if="filtered.length === 0" class="empty">这里什么都没有</li>
    </ul>

    <button v-if="total > remaining" class="clear" type="button" @click="clearDone">
      清除已完成
    </button>
  </main>
</template>

<style scoped>
.page {
  max-width: 560px;
  margin: 60px auto;
  padding: 0 16px;
  font-family: system-ui, -apple-system, 'Microsoft YaHei', sans-serif;
  color: #1f2328;
}
h1 {
  margin: 0 0 6px;
  font-size: 24px;
}
.hint {
  margin: 0 0 22px;
  color: #6b7280;
  font-size: 13px;
}
.row {
  display: flex;
  gap: 8px;
  align-items: center;
}
input {
  flex: 1;
  padding: 10px 12px;
  border: 1px solid #d0d7de;
  border-radius: 8px;
  font-size: 14px;
  outline: none;
}
input:focus {
  border-color: #2f81f7;
}
button {
  padding: 10px 14px;
  border: 1px solid #d0d7de;
  background: #fff;
  border-radius: 8px;
  font-size: 14px;
  cursor: pointer;
}
button:hover {
  background: #f6f8fa;
}
.filters {
  margin: 16px 0 8px;
}
.filters .active {
  background: #2f81f7;
  border-color: #2f81f7;
  color: #fff;
}
.filters .active:hover {
  background: #1f6feb;
}
.spacer {
  flex: 1;
}
small {
  color: #6b7280;
}
.list {
  list-style: none;
  margin: 0;
  padding: 0;
}
.empty {
  padding: 28px 0;
  text-align: center;
  color: #9ca3af;
  font-size: 14px;
}
.clear {
  margin-top: 14px;
  color: #cf222e;
}
</style>
