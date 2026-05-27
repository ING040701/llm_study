"""
LLM 服务 —— 封装大模型 API 调用。

支持任何兼容 OpenAI 接口的 API（OpenAI / DeepSeek / 通义千问 / ollama 等）。

学习要点：
- async/await 异步编程：调用外部 API 时不阻塞服务器
- 流式响应（streaming）：generator + async for，边生成边返回
- httpx.AsyncClient：Python 的异步 HTTP 客户端
"""

import httpx
from app.config import settings


def _build_client() -> httpx.AsyncClient:
    """创建带认证头的 HTTP 客户端"""
    return httpx.AsyncClient(
        base_url=settings.llm_base_url,
        headers={
            "Authorization": f"Bearer {settings.llm_api_key}",
            "Content-Type": "application/json",
        },
        timeout=60.0,  # LLM 调用可能比较慢，给 60 秒超时
    )


async def chat_stream(messages: list[dict[str, str]]):
    """
    流式调用 LLM API。

    参数:
        messages: OpenAI 格式的消息列表
                  [{"role": "system", "content": "..."},
                   {"role": "user", "content": "..."}]

    返回:
        异步生成器，每次 yield 一段文本（SSE 的 delta 内容）
    """
    client = _build_client()
    try:
        async with client.stream(
            "POST",
            "/chat/completions",
            json={
                "model": settings.llm_model,
                "messages": messages,
                "stream": True,
            },
        ) as response:
            response.raise_for_status()
            # 逐行读取 SSE 流
            async for line in response.aiter_lines():
                # SSE 格式: "data: {...json...}"
                if line.startswith("data: "):
                    data = line[6:]  # 去掉 "data: " 前缀
                    if data == "[DONE]":
                        break
                    # 解析 JSON 并提取 delta 内容
                    import json
                    try:
                        chunk = json.loads(data)
                        delta = chunk.get("choices", [{}])[0].get("delta", {})
                        content = delta.get("content", "")
                        if content:
                            yield content
                    except json.JSONDecodeError:
                        continue
    finally:
        await client.aclose()
