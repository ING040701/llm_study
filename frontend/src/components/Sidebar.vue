<!--
  侧边栏 —— 对话列表 + 新建/删除操作。

  Props:
    - conversations: 对话列表数组
    - activeId: 当前选中对话的 ID

  Emits:
    - select: 用户点击某个对话时触发，传递对话 ID
    - create: 用户点击"新建对话"时触发
    - delete: 用户删除对话时触发，传递对话 ID
-->
<template>
  <aside class="sidebar">
    <!-- 新建对话按钮 -->
    <button class="btn-new" @click="$emit('create')">
      + 新建对话
    </button>

    <!-- 对话列表 -->
    <div class="conv-list">
      <div
        v-for="conv in conversations"
        :key="conv.id"
        class="conv-item"
        :class="{ active: conv.id === activeId }"
        @click="$emit('select', conv.id)"
      >
        <div class="conv-title">{{ conv.title }}</div>
        <div class="conv-time">{{ formatTime(conv.updated_at) }}</div>
        <button
          class="btn-delete"
          @click.stop="$emit('delete', conv.id)"
          title="删除对话"
        >
          ×
        </button>
      </div>

      <!-- 空状态 -->
      <div v-if="conversations.length === 0" class="empty-hint">
        暂无对话，点击上方按钮创建
      </div>
    </div>
  </aside>
</template>

<script setup>
defineProps({
  conversations: { type: Array, default: () => [] },
  activeId: { type: Number, default: null },
});

defineEmits(["select", "create", "delete"]);

function formatTime(dateStr) {
  if (!dateStr) return "";
  const d = new Date(dateStr);
  const now = new Date();
  const diff = now - d;
  // 今天内的显示时间，否则显示日期
  if (diff < 86400000 && d.getDate() === now.getDate()) {
    return d.toLocaleTimeString("zh-CN", { hour: "2-digit", minute: "2-digit" });
  }
  return d.toLocaleDateString("zh-CN", { month: "short", day: "numeric" });
}
</script>

<style scoped>
.sidebar {
  width: var(--sidebar-width);
  min-width: var(--sidebar-width);
  height: 100vh;
  background: var(--color-sidebar);
  display: flex;
  flex-direction: column;
  color: var(--color-text-sidebar);
}

.btn-new {
  margin: 16px;
  padding: 10px;
  background: var(--color-primary);
  color: #fff;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
}
.btn-new:hover {
  background: var(--color-primary-hover);
}

.conv-list {
  flex: 1;
  overflow-y: auto;
  padding: 0 8px;
}

.conv-item {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  padding: 12px;
  margin-bottom: 2px;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.15s;
  position: relative;
}
.conv-item:hover {
  background: var(--color-sidebar-hover);
}
.conv-item.active {
  background: var(--color-sidebar-active);
}

.conv-title {
  flex: 1;
  font-size: 14px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  padding-right: 24px;
}
.conv-time {
  font-size: 11px;
  color: #888;
  width: 100%;
}

.btn-delete {
  position: absolute;
  right: 8px;
  top: 50%;
  transform: translateY(-50%);
  background: none;
  border: none;
  color: #666;
  font-size: 18px;
  cursor: pointer;
  padding: 0 4px;
  line-height: 1;
  opacity: 0;
  transition: opacity 0.15s, color 0.15s;
}
.conv-item:hover .btn-delete {
  opacity: 1;
}
.btn-delete:hover {
  color: #e74c3c;
}

.empty-hint {
  text-align: center;
  padding: 32px 16px;
  font-size: 13px;
  color: #666;
}
</style>
