/**
 * API 请求封装 —— 集中管理所有后端 API 调用。
 *
 * 学习要点：
 * - 把 API 调用集中在一个文件，组件不需要关心 URL 和 HTTP 细节
 * - fetch 是浏览器内置的 HTTP 客户端，无需安装第三方库
 * - 流式请求中用 ReadableStream 逐块读取响应
 */

const BASE = "/api";

// ===================== 对话 API =====================

export async function fetchConversations() {
  const res = await fetch(`${BASE}/conversations`);
  if (!res.ok) throw new Error(`获取对话列表失败: ${res.status}`);
  return res.json();
}

export async function createConversation(data = {}) {
  const res = await fetch(`${BASE}/conversations`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error(`创建对话失败: ${res.status}`);
  return res.json();
}

export async function fetchConversation(id) {
  const res = await fetch(`${BASE}/conversations/${id}`);
  if (!res.ok) throw new Error(`获取对话失败: ${res.status}`);
  return res.json();
}

export async function updateConversation(id, data) {
  const res = await fetch(`${BASE}/conversations/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error(`更新对话失败: ${res.status}`);
  return res.json();
}

export async function deleteConversation(id) {
  const res = await fetch(`${BASE}/conversations/${id}`, { method: "DELETE" });
  if (!res.ok && res.status !== 204) throw new Error(`删除对话失败: ${res.status}`);
}

// ===================== 聊天 API（流式） =====================

/**
 * 发送消息并流式接收 AI 回复。
 *
 * @param {number} conversationId 对话 ID
 * @param {string} content 用户消息内容
 * @param {function} onDelta 每收到一段文本时回调
 * @param {function} onDone 流结束时回调，参数为 message_id
 * @param {function} onError 出错时回调
 * @returns {AbortController} 可用于取消请求
 */
export function sendMessageStream(conversationId, content, { onDelta, onDone, onError }) {
  const controller = new AbortController();

  fetch(`${BASE}/chat/${conversationId}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ content }),
    signal: controller.signal,
  })
    .then(async (response) => {
      if (!response.ok) {
        throw new Error(`请求失败: ${response.status}`);
      }
      // ReadableStream：浏览器原生流式读取
      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      let buffer = "";

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        // SSE 数据以 \n\n 分隔
        const parts = buffer.split("\n\n");
        buffer = parts.pop(); // 最后一个可能不完整，留到下次处理

        for (const part of parts) {
          if (part.startsWith("data: ")) {
            try {
              const data = JSON.parse(part.slice(6));
              if (data.type === "delta") {
                onDelta(data.content);
              } else if (data.type === "done") {
                onDone(data.message_id);
              } else if (data.type === "error") {
                onError(data.message);
              }
            } catch {
              // 忽略解析错误
            }
          }
        }
      }
    })
    .catch((err) => {
      if (err.name !== "AbortError") {
        onError(err.message);
      }
    });

  return controller;
}
