<!--
  App.vue —— 根组件，管理全局状态和布局。

  学习要点：
  - Composition API：ref, reactive, computed, watch, onMounted
  - 状态提升：把共享状态放在父组件，通过 props 向下传递，通过 emits 向上通知
  - 父子组件通信：props（父→子）、emits（子→父）
  - 这是 Vue 最核心的编程模式

  组件树：
    App
    ├── Sidebar      (props: conversations, activeId | emits: select, create, delete)
    ├── ChatArea     (props: conversation, streamingContent, isStreaming | emits: send, stop)
    └── WelcomeBanner (纯展示，无 props)
-->
<template>
  <Sidebar
    :conversations="conversations"
    :activeId="activeId"
    @select="selectConversation"
    @create="createConversation"
    @delete="deleteConversation"
  />

  <ChatArea
    v-if="activeConversation"
    :key="activeId"
    :conversation="activeConversation"
    :streamingContent="streamingContent"
    :isStreaming="isStreaming"
    @send="sendMessage"
    @stop="stopStreaming"
  />

  <WelcomeBanner v-else />
</template>

<script setup>
import { ref, computed, onMounted, watch } from "vue";
import Sidebar from "./components/Sidebar.vue";
import ChatArea from "./components/ChatArea.vue";
import WelcomeBanner from "./components/WelcomeBanner.vue";
import {
  fetchConversations,
  createConversation as apiCreateConversation,
  fetchConversation,
  deleteConversation as apiDeleteConversation,
  sendMessageStream,
} from "./api/index.js";

// ===================== 状态定义 =====================

const conversations = ref([]);       // 对话列表（侧边栏用）
const activeId = ref(null);          // 当前选中的对话 ID
const activeConversation = ref(null); // 当前对话详情（含消息）
const streamingContent = ref("");    // 流式输出的临时内容
const isStreaming = ref(false);      // 是否正在等待 AI 回复
let streamController = null;         // 流式请求的 AbortController

// ===================== 生命周期 =====================

onMounted(async () => {
  // 页面加载时获取对话列表
  conversations.value = await fetchConversations();
});

// ===================== 对话操作 =====================

async function selectConversation(id) {
  // 切换对话时，先停止当前流式请求（如果有的话）
  if (isStreaming.value) stopStreaming();
  activeId.value = id;
  activeConversation.value = await fetchConversation(id);
  streamingContent.value = "";
}

async function createConversation() {
  const conv = await apiCreateConversation({ title: "新对话" });
  conversations.value.unshift(conv); // 插入列表最前面
  activeId.value = conv.id;
  activeConversation.value = conv;
  streamingContent.value = "";
}

async function deleteConversation(id) {
  if (!confirm("确定要删除这个对话吗？消息将一并删除。")) return;
  await apiDeleteConversation(id);
  conversations.value = conversations.value.filter((c) => c.id !== id);
  if (activeId.value === id) {
    activeId.value = null;
    activeConversation.value = null;
  }
}

// ===================== 聊天操作 =====================

async function sendMessage(text) {
  if (!text.trim() || isStreaming.value) return;

  // 把用户消息立即显示在界面上（乐观更新）
  const fakeId = Date.now();
  activeConversation.value.messages.push({
    id: fakeId,
    role: "user",
    content: text,
  });

  isStreaming.value = true;
  streamingContent.value = "";

  // 发流式请求
  streamController = sendMessageStream(activeId.value, text, {
    onDelta(chunk) {
      streamingContent.value += chunk;
    },
    onDone() {
      // 流结束：把流式内容固化为一条真实消息，然后重新加载对话
      streamingContent.value = "";
      isStreaming.value = false;
      streamController = null;
      refreshConversation();
    },
    onError(errMsg) {
      streamingContent.value = "";
      isStreaming.value = false;
      streamController = null;
      alert("发送失败: " + errMsg);
      // 刷新以移除失败的用户消息
      refreshConversation();
    },
  });
}

function stopStreaming() {
  if (streamController) {
    streamController.abort();
    streamController = null;
  }
  // 如果已经有部分内容，保存为一个不完整的 AI 消息
  if (streamingContent.value) {
    activeConversation.value.messages.push({
      id: Date.now(),
      role: "assistant",
      content: streamingContent.value + " [已中断]",
    });
  }
  streamingContent.value = "";
  isStreaming.value = false;
}

async function refreshConversation() {
  if (activeId.value) {
    activeConversation.value = await fetchConversation(activeId.value);
    // 同步更新侧边栏列表
    const idx = conversations.value.findIndex((c) => c.id === activeId.value);
    if (idx >= 0) {
      conversations.value[idx] = {
        ...conversations.value[idx],
        title: activeConversation.value.title,
        updated_at: activeConversation.value.updated_at,
      };
    }
  }
}
</script>
