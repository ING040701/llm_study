<!--
  消息气泡 —— 单条聊天消息的展示。

  Props:
    - message: { id, role, content } 角色为 "user" 或 "assistant"
    - isStreaming: 是否正在流式输出中（仅 AI 消息）
-->
<template>
  <div class="bubble-wrapper" :class="message.role">
    <div class="bubble">
      <div class="role-label">{{ message.role === "user" ? "我" : "deepseek_api" }}</div>
      <!--
        AI 消息用 Markdown 渲染，用户消息纯文本。
        v-html 可以渲染 HTML 字符串，但注意只用于可信内容（这里是 AI 返回的内容）。
      -->
      <div
        v-if="message.role === 'assistant'"
        class="content markdown-body"
        v-html="renderedContent"
      ></div>
      <div v-else class="content">{{ message.content }}</div>
      <!-- 流式输出中的闪烁光标 -->
      <span v-if="isStreaming" class="cursor">|</span>
    </div>
  </div>
</template>

<script setup>
import { computed } from "vue";
import { marked } from "marked";

const props = defineProps({
  message: { type: Object, required: true },
  isStreaming: { type: Boolean, default: false },
});

// marked 配置：让链接在新标签页打开
marked.setOptions({ breaks: true, gfm: true });

const renderedContent = computed(() => {
  return marked.parse(props.message.content || "");
});
</script>

<style scoped>
.bubble-wrapper {
  display: flex;
  margin-bottom: 16px;
  padding: 0 24px;
}
/* 用户消息靠右，AI 消息靠左 */
.bubble-wrapper.user {
  justify-content: flex-end;
}
.bubble-wrapper.assistant {
  justify-content: flex-start;
}

.bubble {
  max-width: 75%;
  padding: 12px 16px;
  border-radius: var(--radius);
  position: relative;
}
.bubble-wrapper.user .bubble {
  background: var(--color-user-bubble);
  color: #fff;
  border-bottom-right-radius: 4px;
}
.bubble-wrapper.assistant .bubble {
  background: var(--color-ai-bubble);
  border: 1px solid var(--color-border);
  border-bottom-left-radius: 4px;
}

.role-label {
  font-size: 11px;
  font-weight: 600;
  margin-bottom: 4px;
  opacity: 0.6;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.bubble-wrapper.user .role-label {
  text-align: right;
}

.content {
  font-size: 14px;
  line-height: 1.6;
  word-break: break-word;
}

.cursor {
  display: inline-block;
  animation: blink 0.8s infinite;
  font-weight: bold;
  color: var(--color-primary);
}
@keyframes blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}
</style>
