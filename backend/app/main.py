"""
FastAPI 应用入口 —— 创建 app，注册路由，配置 CORS，启动时建表。

学习要点：
- `lifespan`：FastAPI 的启动/关闭生命周期钩子
- `add_middleware`：配置 CORS 允许前端跨域访问
- `include_router`：把路由模块注册到主应用
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import conversations, chat


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    FastAPI 生命周期管理：
    - 启动时：自动创建数据库表（如果不存在）
    - 关闭时：释放资源
    """
    # 启动时执行
    Base.metadata.create_all(bind=engine)
    yield
    # 关闭时执行（这里暂时不需要做什么）


app = FastAPI(
    title="AI 聊天助手 用来学习的",
    description="后端",
    version="0.3.0",
    lifespan=lifespan,
    contact={
        "name": "hm",
        "email": "hm0407014",
    }
)

# CORS 配置 —— 允许前端（开发时运行在不同端口）访问后端
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite 默认端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(conversations.router)
app.include_router(chat.router)


@app.get("/api/health")
def health_check():
    """健康检查接口 —— 验证服务是否正常运行"""
    return {"status": "ok", "message": "AI Chat API is running"}
