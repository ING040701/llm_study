"""
数据库连接 —— 创建 SQLAlchemy 引擎和会话工厂。

学习要点：
- `Engine` 是连接池的入口，全局只需要一个
- `SessionLocal` 是工厂函数，每次请求调用它创建一个新的数据库会话
- `DeclarativeBase` 是所有 ORM 模型的基类
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import settings

# 创建数据库引擎
# SQLite 需要 check_same_thread=False，否则 FastAPI 异步下会报错
engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {},
    echo=False,  # 设 True 可以看到 SQL 日志
)

# 会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# ORM 模型基类
class Base(DeclarativeBase):
    pass


def get_db():
    """
    FastAPI 依赖注入 —— 每个请求自动获取/释放数据库会话。

    用法：
        @router.get("/something")
        def handler(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
