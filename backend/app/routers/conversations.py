"""
对话 CRUD API —— 创建、查询、更新、删除对话。

学习要点：
- RESTful API 设计：GET/POST/PUT/DELETE 对应 CRUD
- Depends(get_db)：FastAPI 的依赖注入，自动管理数据库会话生命周期
- HTTPException：返回标准的 HTTP 错误响应
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Conversation
from app.schemas import ConversationCreate, ConversationUpdate, ConversationListItem, ConversationDetail

router = APIRouter(prefix="/api/conversations", tags=["对话管理"])


@router.get("", response_model=list[ConversationListItem])
def list_conversations(db: Session = Depends(get_db)):
    """
    获取所有对话列表，按最后更新时间倒序排列。

    列表接口通常只返回摘要信息（id + title + 时间），
    不包含完整的消息内容，避免数据量过大。
    """
    conversations = (
        db.query(Conversation)
        .order_by(Conversation.updated_at.desc())
        .all()
    )
    return conversations


@router.post("", response_model=ConversationDetail, status_code=201)
def create_conversation(body: ConversationCreate, db: Session = Depends(get_db)):
    """
    创建新对话。

    请求体示例：
        {"title": "学习 Python", "system_prompt": "你是一个 Python 专家"}
    """
    conversation = Conversation(
        title=body.title,
        system_prompt=body.system_prompt,
    )
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation


@router.get("/{conversation_id}", response_model=ConversationDetail)
def get_conversation(conversation_id: int, db: Session = Depends(get_db)):
    """
    获取对话详情，包含所有消息历史。

    前端进入某个对话时会调用此接口加载历史消息。
    """
    conversation = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="对话不存在")
    return conversation


@router.put("/{conversation_id}", response_model=ConversationDetail)
def update_conversation(conversation_id: int, body: ConversationUpdate, db: Session = Depends(get_db)):
    """
    更新对话（标题、系统提示词）。
    传什么字段就更新什么字段，不传的不变（部分更新/PATCH 语义）。
    """
    conversation = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="对话不存在")

    if body.title is not None:
        conversation.title = body.title
    if body.system_prompt is not None:
        conversation.system_prompt = body.system_prompt

    db.commit()
    db.refresh(conversation)
    return conversation


@router.delete("/{conversation_id}", status_code=204)
def delete_conversation(conversation_id: int, db: Session = Depends(get_db)):
    """
    删除对话及其所有消息（cascade 自动删除关联的消息）。
    返回 204 No Content 表示成功且无响应体。
    """
    conversation = db.query(Conversation).filter(Conversation.id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="对话不存在")

    db.delete(conversation)
    db.commit()
    return None  # 204
