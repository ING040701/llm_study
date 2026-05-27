<!--
  欢迎横幅 —— 没有选中对话时显示的空状态页面。

  Props: 无
  纯展示组件，不需要接收任何数据。
-->
<template>
  <div class="welcome">
    <div class="welcome-icon">🤖</div>
    <h2>AI Chat Assistant</h2>
    <p>选择一个对话，或创建一个新对话开始聊天</p>
    <p class="welcome-hint">
      支持 Markdown 渲染 · 流式响应 · 多对话管理
    </p>
  </div>
</template>

<script setup>
// 纯展示组件，无逻辑
</script>

<style scoped>
.welcome {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: var(--color-text-light);
  text-align: center;
  user-select: none;
}
.welcome-icon {
  font-size: 64px;
  margin-bottom: 16px;
}
.welcome h2 {
  font-size: 24px;
  color: var(--color-text);
  margin-bottom: 8px;
}
.welcome p {
  font-size: 14px;
}
.welcome-hint {
  margin-top: 24px;
  font-size: 12px;
  color: #bbb;
}
</style>
