"""
Pydantic 模型（Schema）—— 定义 API 请求和响应的数据结构。

学习要点：
- 这不是数据库模型，是 API 层的数据"形状"
- Pydantic 自动校验类型、必填/可选
- ConfigDict(from_attributes=True) 让它能从 SQLAlchemy ORM 对象自动转换

分层关系：
    前端 ←→ [Schemas] ←→ [Routers] ←→ [Services] ←→ [Models] ←→ 数据库
"""

from datetime import datetime
from pydantic import BaseModel, ConfigDict


# ===================== Message =====================

class MessageResponse(BaseModel):
    """返回给前端的消息数据"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    role: str
    content: str
    created_at: datetime


# ===================== Conversation =====================

class ConversationCreate(BaseModel):
    """创建新对话的请求体"""
    title: str = "新对话"
    system_prompt: str = ""


class ConversationUpdate(BaseModel):
    """更新对话的请求体（所有字段可选）"""
    title: str | None = None
    system_prompt: str | None = None


class ConversationListItem(BaseModel):
    """对话列表项 —— 列表页只显示摘要，不含完整消息"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    system_prompt: str
    created_at: datetime
    updated_at: datetime


class ConversationDetail(BaseModel):
    """对话详情 —— 含所有消息"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    system_prompt: str
    created_at: datetime
    updated_at: datetime
    messages: list[MessageResponse] = []


# ===================== Chat =====================

class ChatRequest(BaseModel):
    """发送聊天消息的请求体"""
    content: str
