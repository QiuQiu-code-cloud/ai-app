<script setup lang="ts">
import type { Todo } from '../types'

// 组件通信：props 往下传数据，emit 往上抛事件
defineProps<{ todo: Todo }>()
const emit = defineEmits<{
  toggle: [id: number]
  remove: [id: number]
}>()
</script>

<template>
  <li class="item" :class="{ done: todo.completed }">
    <label>
      <input
        type="checkbox"
        :checked="todo.completed"
        @change="emit('toggle', todo.id)"
      />
      <span>{{ todo.title }}</span>
    </label>
    <button type="button" @click="emit('remove', todo.id)">删除</button>
  </li>
</template>

<style scoped>
.item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 12px 4px;
  border-bottom: 1px solid #eaeef2;
}
.item label {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 15px;
  cursor: pointer;
}
.done span {
  color: #9ca3af;
  text-decoration: line-through;
}
.item button {
  padding: 6px 10px;
  border: 1px solid transparent;
  background: transparent;
  color: #cf222e;
  font-size: 13px;
  border-radius: 6px;
  cursor: pointer;
}
.item button:hover {
  background: #ffebe9;
}
</style>
