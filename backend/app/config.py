"""
应用配置 —— 从 .env 文件和环境变量读取配置。

使用 pydantic-settings 可以自动校验配置项是否存在、类型是否正确。
如果没有配置 .env 文件，LLM 相关配置会使用默认值（app 仍可启动，但聊天功能不可用）。
"""

import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # LLM 配置
    llm_api_key: str = "sk-placeholder"
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"

    # 数据库
    database_url: str = "sqlite:///./data/chat.db"

    # 让 pydantic-settings 从 .env 文件读取
    model_config = {"env_file": ".env", "env_file_encoding": "utf-8", "extra": "ignore"}


# 全局唯一的配置实例，其他模块直接 import 这个对象即可
settings = Settings()
