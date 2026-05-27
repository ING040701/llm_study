"""
聊天 API —— 发送消息并获取 AI 流式回复。

学习要点：
- SSE（Server-Sent Events）：服务器主动向浏览器推送数据
- StreamingResponse：FastAPI 的流式响应，media_type="text/event-stream"
- async generator：Python 异步生成器，边生成数据边发送
- 消息保存到数据库：用户消息立即保存，AI 回复在流结束后保存
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette.responses import StreamingResponse
from app.database import get_db
from app.models import Conversation, Message
from app.schemas import ChatRequest
from app.services.llm import chat_stream
import json

router = APIRouter(prefix="/api/chat", tags=["聊天"])


def _make_sse(data: dict) -> str:
    """将字典转换为 SSE 格式的字符串"""
    return f"data: {json.dumps(data, ensure_ascii=False)}\n\n"


@router.post("/{conversation_id}")
async def chat(conversation_id: int, body: ChatRequest, db: Session = Depends(get_db)):
    """
    发送消息并获取 AI 流式回复。

    请求体：
        {"content": "你好，请介绍一下自己"}

    返回 SSE 流：
        data: {"type": "delta", "

        content": "你好"}\n\n
        data: {"type": "delta", "content": "！我"}\n\n
        ...
        data: {"type": "done", "message_id": 42}\n\n
        data: {"type": "error", "message": "..."}\n\n
    """
    # 1. 查找对话
    conversation = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="对话不存在")


    # 2. 保存用户消息
    user_msg = Message(conversation_id=conversation_id, role="user", content=body.content)
    db.add(user_msg)
    db.commit()

    # 3. 构建发送给 LLM 的消息列表
    llm_messages = []
    if conversation.system_prompt:
        llm_messages.append({"role": "system", "content": conversation.system_prompt})
    # 加入历史消息（最近的 20 条，避免超出 LLM 上下文窗口）
    history = (
        db.query(Message)
        .filter(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.asc())
        .all()
    )
    for msg in history:
        llm_messages.append({"role": msg.role, "content": msg.content})

    # 4. 异步生成器 —— 流式返回 AI 回复
    async def generate():
        full_content = ""
        try:
            async for chunk in chat_stream(llm_messages):
                full_content += chunk
                yield _make_sse({"type": "delta", "content": chunk})

            # 流结束，保存 AI 回复到数据库
            assistant_msg = Message(
                conversation_id=conversation_id,
                role="assistant",
                content=full_content,
            )
            db.add(assistant_msg)
            db.commit()
            db.refresh(assistant_msg)

            # 通知前端流结束，带回 message_id
            yield _make_sse({"type": "done", "message_id": assistant_msg.id})
        except Exception as e:
            yield _make_sse({"type": "error", "message": str(e)})

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",  # 禁用 nginx 缓冲
        },
    )
