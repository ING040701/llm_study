<!--
  聊天区域 —— 消息列表 + 底部输入框。

  Props:
    - conversation: 当前对话详情对象 { id, title, messages, system_prompt }
    - streamingContent: 正在流式输出的临时内容字符串
    - isStreaming: 是否正在等待 AI 回复

  Emits:
    - send: 用户发送消息时触发，传递消息文本
    - stop: 用户点击停止按钮时触发
-->
<template>
  <div class="chat-area">
    <!-- 顶部标题栏 -->
    <header class="chat-header">
      <h3>{{ conversation.title }}</h3>
      <span v-if="conversation.system_prompt" class="prompt-badge">有系统提示词</span>
    </header>

    <!-- 消息列表 -->
    <div class="message-list" ref="messageListRef">
      <MessageBubble
        v-for="msg in conversation.messages"
        :key="msg.id"
        :message="msg"
      />

      <!-- 流式输出中的临时 AI 消息 -->
      <MessageBubble
        v-if="streamingContent || isStreaming"
        :message="{ id: -1, role: 'assistant', content: streamingContent }"
        :is-streaming="isStreaming"
      />

      <!-- 空对话提示 -->
      <div v-if="conversation.messages.length === 0 && !isStreaming" class="empty-chat">
        发送一条消息开始对话
      </div>
    </div>

    <!-- 底部输入区 -->
    <div class="input-area">
      <textarea
        v-model="inputText"
        class="input-box"
        placeholder="输入消息... (Enter 发送, Shift+Enter 换行)"
        rows="1"
        :disabled="isStreaming"
        @keydown.enter.exact.prevent="handleSend"
        @input="autoResize"
        ref="inputRef"
      ></textarea>
      <button
        v-if="!isStreaming"
        class="btn-send"
        :disabled="!inputText.trim()"
        @click="handleSend"
      >
        发送
      </button>
      <button v-else class="btn-stop" @click="$emit('stop')">
        停止
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, watch } from "vue";
import MessageBubble from "./MessageBubble.vue";

const props = defineProps({
  conversation: { type: Object, required: true },
  streamingContent: { type: String, default: "" },
  isStreaming: { type: Boolean, default: false },
});

const emit = defineEmits(["send", "stop"]);

const inputText = ref("");
const inputRef = ref(null);
const messageListRef = ref(null);

// 自动滚动到底部
function scrollToBottom() {
  nextTick(() => {
    if (messageListRef.value) {
      messageListRef.value.scrollTop = messageListRef.value.scrollHeight;
    }
  });
}
// 每当消息列表变化或流式内容更新时，滚动到底部
watch(
  () => [
    props.conversation.messages?.length,
    props.streamingContent,
    props.isStreaming,
  ],
  scrollToBottom,
  { deep: false }
);

// 自动调整 textarea 高度
function autoResize() {
  const el = inputRef.value;
  if (el) {
    el.style.height = "auto";
    el.style.height = Math.min(el.scrollHeight, 120) + "px";
  }
}

function handleSend() {
  const text = inputText.value.trim();
  if (!text || props.isStreaming) return;
  emit("send", text);
  inputText.value = "";
  // 重置 textarea 高度
  nextTick(() => {
    if (inputRef.value) inputRef.value.style.height = "auto";
  });
}
</script>

<style scoped>
.chat-area {
  flex: 1;
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: var(--color-bg);
}

.chat-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 16px 24px;
  background: #fff;
  border-bottom: 1px solid var(--color-border);
  min-height: 56px;
}
.chat-header h3 {
  font-size: 16px;
  font-weight: 600;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.prompt-badge {
  font-size: 11px;
  background: #f0edff;
  color: var(--color-primary);
  padding: 2px 8px;
  border-radius: 10px;
  white-space: nowrap;
}

.message-list {
  flex: 1;
  overflow-y: auto;
  padding: 24px 0;
}

.empty-chat {
  text-align: center;
  color: var(--color-text-light);
  font-size: 14px;
  margin-top: 60px;
}

.input-area {
  display: flex;
  align-items: flex-end;
  gap: 8px;
  padding: 16px 24px;
  background: #fff;
  border-top: 1px solid var(--color-border);
}

.input-box {
  flex: 1;
  padding: 10px 14px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius);
  font-size: 14px;
  font-family: inherit;
  resize: none;
  outline: none;
  max-height: 120px;
  line-height: 1.5;
}
.input-box:focus {
  border-color: var(--color-primary);
}

.btn-send,
.btn-stop {
  padding: 10px 20px;
  border: none;
  border-radius: var(--radius);
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
  white-space: nowrap;
}
.btn-send {
  background: var(--color-primary);
  color: #fff;
}
.btn-send:hover:not(:disabled) {
  background: var(--color-primary-hover);
}
.btn-send:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}
.btn-stop {
  background: #e74c3c;
  color: #fff;
}
.btn-stop:hover {
  background: #c0392b;
}
</style>
