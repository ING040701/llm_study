"""
ORM 模型 —— Python 类与数据库表的映射。

学习要点：
- 每个类对应一张数据库表
- 每个属性对应一个列
- Column() 定义列的类型和约束
- relationship() 定义表之间的关系
"""

import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Conversation(Base):
    """对话表 —— 一个 Conversation 包含多条 Message"""

    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), default="新对话")
    system_prompt = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    # 一对多关系：一个对话有多条消息
    # cascade="all, delete-orphan" 表示删除对话时，自动删除其下所有消息
    messages = relationship("Message", back_populates="conversation", cascade="all, delete-orphan")


class Message(Base):
    """消息表 —— 对话中的每一条消息"""

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False)
    role = Column(String(20), nullable=False)  # "user" 或 "assistant"
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    # 多对一：多条消息属于一个对话
    conversation = relationship("Conversation", back_populates="messages")
