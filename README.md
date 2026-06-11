# AI Chat Assistant — Python 全栈学习项目

一个完整的 AI 聊天助手 Web 应用，专为 **Python 初学者转全栈开发** 设计。

## 项目简介

这是一个功能完整的 AI 聊天应用，你可以：

- 创建多个对话，每个对话有独立的消息历史
- 与 AI 实时聊天，回复会**逐字流式显示**（像 ChatGPT 一样）
- 为每个对话设置**系统提示词**，控制 AI 的角色和行为
- AI 回复支持 **Markdown 渲染**（代码高亮、表格、列表等）

通过这个项目你将学到：


| 知识点            | 具体内容                                   |
| -------------- | -------------------------------------- |
| FastAPI 路由     | GET/POST/PUT/DELETE RESTful API 设计     |
| 异步编程           | `async/await`、异步生成器、流式响应               |
| SQLAlchemy ORM | 建表、CRUD、一对多关系、cascade 删除               |
| Pydantic       | 请求/响应数据校验、ORM 模式转换                     |
| Vue 3 组件化      | 单文件组件（SFC）、props/emits 通信              |
| 响应式数据          | `ref`、`computed`、`watch`               |
| 流式数据处理         | SSE（Server-Sent Events）、ReadableStream |
| 跨域问题           | CORS 配置、Vite 代理                        |
| 环境管理           | uv 管理 Python 依赖、.env 配置                |
| 容器化            | Docker Compose 开发环境（可选）                |


---

## 技术栈


| 层        | 技术                             | 为什么选它                             |
| -------- | ------------------------------ | --------------------------------- |
| 后端框架     | **FastAPI**                    | Python 异步框架，性能好，自动生成 API 文档       |
| ORM      | **SQLAlchemy 2.0**             | Python 最流行的数据库工具，写 Python 代码操作数据库 |
| 数据库      | **SQLite**                     | 零配置，一个文件就是数据库，部署时随时可换成 PostgreSQL |
| 数据校验     | **Pydantic v2**                | FastAPI 内置，定义接口的输入输出格式            |
| HTTP 客户端 | **httpx**                      | 支持异步，用来调用 LLM API                 |
| 前端框架     | **Vue 3** (Composition API)    | 渐进式框架，易上手，生态好                     |
| 构建工具     | **Vite**                       | 秒级启动，开发体验极好                       |
| Markdown | **marked**                     | 轻量库，把 Markdown 转 HTML             |
| 包管理      | **uv** (Python) + **npm** (前端) | uv 是 Rust 写的 pip 替代品，快 10-100 倍   |


---

## 环境准备

### 你需要安装的工具

1. **Python 3.11+**：[python.org](https://www.python.org/downloads/) 下载安装
2. **Node.js 18+**：[nodejs.org](https://nodejs.org/) 下载 LTS 版
3. **uv**：Python 包管理器

```bash
# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Mac / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

1. **一个 LLM API Key**：
  - DeepSeek：[https://platform.deepseek.com](https://platform.deepseek.com（国内可用，便宜）)
2. **Docker Desktop**：[https://docs.docker.com/desktop/setup/install/windows-install/](https://docs.docker.com/desktop/setup/install/windows-install/)

安装完成后验证：

```bash
python --version   # 应显示 Python 3.11+
node --version     # 应显示 v18+
uv --version       # 应显示 uv 版本号
```

---

## 项目结构

```
D:\Worktest\
├── README.md                      ← 你正在读的文件
├── .gitignore                     ← 告诉 git 哪些文件不提交
├── docker-compose.yml             ← Docker Compose 编排（开发模式）
├── .dockerignore                  ← Docker 构建时忽略的文件
│
├── backend/                       ← 后端（Python + FastAPI）
│   ├── Dockerfile                 ← 后端容器镜像定义
│   ├── .dockerignore
│   ├── pyproject.toml             ← 项目元数据 + 依赖声明
│   ├── .env.example               ← 配置模板（复制为 .env 填入你的 key）
│   ├── .env                       ← 你的真实配置（不提交到 git）
│   ├── data/                      ← SQLite 数据库文件（自动生成）
│   │   └── chat.db
│   └── app/
│       ├── __init__.py            ← 让 app 成为 Python 包
│       ├── main.py                ← 应用入口：创建 app、注册路由、配置 CORS
│       ├── config.py              ← 读取 .env 配置（LLM Key、数据库路径等）
│       ├── database.py            ← 数据库连接（引擎 + 会话工厂）
│       ├── models.py              ← ORM 模型（Python 类 ↔ 数据库表）
│       ├── schemas.py             ← Pydantic 模型（API 的请求/响应结构）
│       ├── routers/
│       │   ├── __init__.py
│       │   ├── conversations.py   ← 对话 CRUD API
│       │   └── chat.py            ← 聊天 API（流式 SSE 响应）
│       └── services/
│           ├── __init__.py
│           └── llm.py             ← LLM API 调用封装
│
└── frontend/                      ← 前端（Vue 3 + Vite）
    ├── Dockerfile                 ← 前端容器镜像定义
    ├── .dockerignore
    ├── package.json               ← npm 依赖声明
    ├── index.html                 ← HTML 入口
    ├── vite.config.js             ← Vite 配置（含 API 代理）
    └── src/
        ├── main.js                ← Vue 入口（创建 app 并挂载）
        ├── App.vue                ← 根组件（全局状态 + 布局）
        ├── style.css              ← 全局样式 + CSS 变量
        ├── api/
        │   └── index.js           ← 封装后端 API 调用
        └── components/
            ├── Sidebar.vue        ← 侧边栏：对话列表
            ├── ChatArea.vue       ← 聊天区域：消息 + 输入框
            ├── MessageBubble.vue  ← 消息气泡（含 Markdown 渲染）
            └── WelcomeBanner.vue  ← 空状态欢迎页
```

### 文件分层思想

```
前端                         后端
┌─────────────┐            ┌──────────────────────────────┐
│ components/ │  HTTP      │ routers/    → API 路由层     │
│ (UI 展示)   │ ←───────→ │ services/   → 业务逻辑层     │
│ api/        │  JSON/SSE  │ models.py   → 数据库模型层   │
│ (请求封装)   │            │ schemas.py  → 数据校验层    │
└─────────────┘            └──────────────────────────────┘
```

每一层只管自己的事，不越界：

- **routers/** 只负责接收请求、返回响应，不写业务逻辑
- **services/** 只负责业务逻辑（如调用 LLM API），不关心 HTTP
- **models.py** 只定义数据库结构，不关心业务
- **schemas.py** 只定义输入输出格式，不关心数据怎么存的
- **components/** 只负责渲染 UI，API 调用统一走 `api/` 模块

---

## 快速开始

> 已安装 Docker Desktop？可跳过本节，直接看 [Docker 开发部署](#docker-开发部署可选)。

### 第一步：配置后端环境

```bash
# 1. 进入后端目录
cd backend

# 2. 安装 Python 依赖（uv 自动创建虚拟环境）
uv sync

# 3. 创建配置文件
cp .env.example .env

# 4. 编辑 .env 文件，填入你的 API Key 和配置
# 用记事本或 VS Code 打开 .env，修改这三行：
#   LLM_API_KEY=sk-你的真实key
#   LLM_BASE_URL=https://api.deepseek.com/v1   （如果用 DeepSeek）
#   LLM_MODEL=deepseek-chat
```

`.env` 文件示例（以 DeepSeek 为例）：

```ini
LLM_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
LLM_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
DATABASE_URL=sqlite:///./data/chat.db
```

> **国内用户推荐 DeepSeek**：注册即送额度，API 兼容 OpenAI 格式，价格便宜。
> 如果你用 ollama 本地模型：`LLM_BASE_URL=http://localhost:11434/v1`，`LLM_MODEL=qwen2.5`

### 第二步：启动后端

```bash
# 在 backend 目录下
uv run uvicorn app.main:app --reload
```

看到以下输出说明后端启动成功：

```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Started reloader process
INFO:     Started server process
```

验证：浏览器打开 [http://localhost:8000/docs](http://localhost:8000/docs) → 看到 **Swagger 自动生成的 API 文档**，可以直接在网页上测试 API。

### 第三步：配置并启动前端

打开**新的终端窗口**：

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 启动开发服务器
npm run dev
```

看到以下输出说明前端启动成功：

```
VITE v6.x.x  ready in xxx ms
➜  Local:   http://localhost:5173/
```

### 第四步：开始使用

浏览器打开 [http://localhost:5173/，你会看到：](http://localhost:5173/，你会看到：)

1. 左边是深色侧边栏，点击 **"+ 新建对话"** 创建第一个对话
2. 点击对话进入聊天界面
3. 在底部输入框输入消息，按 Enter 发送
4. AI 回复会**逐字出现**（流式输出效果）
5. AI 的代码块、列表等会用 Markdown 格式渲染

---

## Docker 开发部署（可选）

如果你已经安装了 **Docker Desktop**，可以用容器跑整个开发环境，**不必在本地单独安装 Python / Node / uv**。容器内仍保留热重载：改 `backend/app/` 或 `frontend/src/` 下的代码会自动生效。

### 架构说明

```
浏览器 (localhost:5173)
    │
    ▼
frontend 容器 ── Vite dev + HMR，/api 代理到 backend
    │
    ▼
backend 容器 ── uvicorn --reload，读取 backend/.env
    │
    ▼
云端 LLM API
```

浏览器始终访问 `http://localhost:5173`；前端容器内 Vite 把 `/api` 转发到 Compose 服务名 `backend:8000`（容器里 `localhost` 指自己，不能直接写 `localhost:8000` 访问后端）。

### 前置条件

1. **Docker Desktop 已安装并启动**（Win10 建议启用 WSL2 后端）
2. 项目在 `D:` 盘时，需在 Docker Desktop → **Settings → Resources → File sharing** 中允许该盘共享
3. 已准备好 `backend/.env`（见下方第一步）

### 第一步：配置环境变量

```powershell
cd D:\Worktest\backend
copy .env.example .env
# 用记事本或 VS Code 编辑 .env，填入 LLM_API_KEY、LLM_BASE_URL、LLM_MODEL
```

`.env` 内容与「快速开始」中相同，例如 DeepSeek：

```ini
LLM_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
LLM_BASE_URL=https://api.deepseek.com/v1
LLM_MODEL=deepseek-chat
DATABASE_URL=sqlite:///./data/chat.db
```

### 第二步：启动容器

```powershell
cd D:\Worktest
docker compose up --build
```

首次或修改 `Dockerfile` 后需要 `--build`；之后可直接 `docker compose up`。

后台运行：

```powershell
docker compose up -d
```

### 第三步：验证


| 地址                                                                   | 说明             |
| -------------------------------------------------------------------- | -------------- |
| [http://localhost:5173](http://localhost:5173)                       | 前端页面           |
| [http://localhost:8000/docs](http://localhost:8000/docs)             | Swagger API 文档 |
| [http://localhost:8000/api/health](http://localhost:8000/api/health) | 健康检查           |


### 常用命令

```powershell
# 查看容器状态
docker compose ps

# 查看日志
docker compose logs backend
docker compose logs frontend

# 停止并删除容器（数据库卷 backend-data 会保留）
docker compose down

# 依赖异常时强制重建
docker compose build --no-cache
docker compose up
```

### 设计要点（为什么这样配）


| 配置                                           | 原因                                                          |
| -------------------------------------------- | ----------------------------------------------------------- |
| `VITE_API_PROXY_TARGET=http://backend:8000`  | Compose 为每个 service 创建 DNS 名，容器间用服务名通信                      |
| `backend-venv` / `frontend-node-modules` 命名卷 | Windows 挂载源码时，避免宿主机目录覆盖 Linux 容器内的 `.venv` / `node_modules` |
| `backend-data` 命名卷                           | SQLite 数据持久化，`docker compose down` 后对话不会丢                   |
| uvicorn / Vite 加 `--host 0.0.0.0`            | 容器外（你的浏览器）才能访问容器内的端口                                        |


本地不用 Docker、直接 `npm run dev` 时，Vite 仍默认代理到 `http://localhost:8000`，行为与改 Docker 之前一致。

### Docker 常见问题


| 现象                    | 可能原因                    | 处理                                         |
| --------------------- | ----------------------- | ------------------------------------------ |
| 前端能开但发消息失败            | 未创建 `.env` 或 API Key 错误 | `docker compose logs backend`              |
| `ModuleNotFoundError` | 依赖未正确装进卷                | `docker compose build --no-cache backend`  |
| 改代码不热更                | 挂载路径异常                  | 确认 `docker-compose.yml` 中 `./backend:/app` |
| 5173 / 8000 端口被占用     | 本地仍在跑 uvicorn / npm     | 停掉本地进程，或改 compose 里的端口映射                   |


---

## API 接口一览

启动后端后访问 [http://localhost:8000/docs](http://localhost:8000/docs) 可以看到交互式 API 文档。

### 对话管理


| 方法     | 路径                      | 说明             |
| ------ | ----------------------- | -------------- |
| GET    | /api/conversations      | 获取所有对话列表       |
| POST   | /api/conversations      | 创建新对话          |
| GET    | /api/conversations/{id} | 获取对话详情（含消息历史）  |
| PUT    | /api/conversations/{id} | 更新对话（标题、系统提示词） |
| DELETE | /api/conversations/{id} | 删除对话（级联删除消息）   |


### 聊天


| 方法   | 路径                          | 说明                   |
| ---- | --------------------------- | -------------------- |
| POST | /api/chat/{conversation_id} | 发送消息，返回 **SSE 流式响应** |


### 健康检查


| 方法  | 路径          | 说明       |
| --- | ----------- | -------- |
| GET | /api/health | 检查服务是否运行 |


### 请求/响应示例

**创建带系统提示词的对话：**

```json
POST /api/conversations
{
  "title": "Python 学习助手",
  "system_prompt": "你是一位 Python 教学专家，用简单易懂的中文回答问题，多举例子。"
}
```

**发送消息后收到的 SSE 流：**

```
data: {"type":"delta","content":"你好"}

data: {"type":"delta","content":"！我"}

data: {"type":"delta","content":"是"}

data: {"type":"done","message_id":42}
```

---

## 核心概念讲解

### 1. FastAPI + async/await 异步编程

```python
# 普通同步函数（会阻塞）
def get_data():
    response = requests.get(url)  # 等在这里，什么都不能做
    return response.json()

# 异步函数（不阻塞，可以同时处理其他请求）
async def get_data():
    async with httpx.AsyncClient() as client:
        response = await client.get(url)  # 去干别的事，等结果回来再继续
        return response.json()
```

FastAPI 会自动把 `async def` 的函数跑在事件循环里，让服务器能同时处理大量请求。

### 2. Pydantic 数据校验

```python
class ChatRequest(BaseModel):
    content: str  # 如果前端发了 { "content": 123 }，Pydantic 自动报错

# 在路由中使用
@router.post("/chat")
def chat(body: ChatRequest):  # FastAPI 自动把请求体转成 ChatRequest 对象
    print(body.content)  # body.content 一定是 str 类型
```

### 3. SQLAlchemy ORM

```python
# 不用 ORM（写 SQL 字符串）
db.execute("SELECT * FROM conversations WHERE id = ?", [1])

# 用 ORM（写 Python 代码，自动生成 SQL）
db.query(Conversation).filter(Conversation.id == 1).first()

# 一对多关系
conv = db.query(Conversation).first()
print(conv.messages)  # 自动查出该对话的所有消息，无需手动 JOIN
```

### 4. SSE 流式响应原理

```
普通 HTTP：  客户端 ──请求──→ 服务器 ──一次性返回──→ 客户端（连接关闭）

SSE 流式：   客户端 ──请求──→ 服务器 ──data──→
                              └────data──→
                              └────data──→  （连接保持，不断推送）
                              └────done──→ 客户端（连接关闭）
```

后端用 `StreamingResponse` + 异步生成器，前端用 `ReadableStream` 逐块读取。

### 5. Vue 3 Composition API

```javascript
// Vue 2 风格（Options API）
export default {
  data() { return { count: 0 } },
  methods: { increment() { this.count++ } }
}

// Vue 3 风格（Composition API）—— 本项目用的
const count = ref(0)          // 响应式数据
const doubled = computed(() => count.value * 2)  // 计算属性
watch(count, (newVal) => {    // 监听变化
  console.log('count 变了:', newVal)
})
```

### 6. 组件通信：props 向下，emits 向上

```
App.vue（父组件，持有状态）
  │
  ├── props  ──→  Sidebar.vue  拿到 conversations 列表，渲染出来
  │
  ├── emits  ←──  Sidebar.vue  用户点击了某个对话，通知父组件
  │
  ├── props  ──→  ChatArea.vue  拿到当前对话的消息，渲染出来
  │
  └── emits  ←──  ChatArea.vue  用户发了消息，通知父组件
```

**永远不要让子组件直接修改父组件的数据**——子组件通过 emit 通知父组件，由父组件来改。这叫做"单向数据流"。

### 7. CORS 跨域问题

开发时前后端跑在不同端口（5173 vs 8000），浏览器会阻止跨域请求。

两种解决方案，本项目都用了：

1. **后端 CORS 中间件**（`main.py`）：允许 `localhost:5173` 的请求
2. **Vite 开发代理**（`vite.config.js`）：把前端的 `/api` 请求转发到 `localhost:8000`

---

## 数据库设计

```
conversations（对话表）          messages（消息表）
┌──────────────────────┐       ┌──────────────────────────┐
│ id (PK)              │←──────│ conversation_id (FK)     │
│ title                │       │ id (PK)                  │
│ system_prompt        │       │ role (user/assistant)    │
│ created_at           │       │ content                  │
│ updated_at           │       │ created_at               │
└──────────────────────┘       └──────────────────────────┘
  一个对话 ──── 包含 ────→ 多条消息
  （一对多关系，删除对话时 cascade 自动删除所有消息）
```

---

## 常见问题

### Q: 启动后台报 "ModuleNotFoundError: No module named 'app'"

确保你在 `backend/` 目录下运行命令，且已经执行过 `uv sync`。

### Q: "Connection refused" / 发送消息没反应

1. 确认后端正在运行（看到 Uvicorn 的日志）
2. 确认 `.env` 文件中填了正确的 API Key
3. 打开浏览器开发者工具 (F12) → Console / Network 查看具体错误

### Q: 想换一个 LLM 模型

修改 `.env` 中的 `LLM_BASE_URL` 和 `LLM_MODEL` 即可。任何兼容 OpenAI 接口的 API 都能用：

- **DeepSeek**: `LLM_BASE_URL=https://api.deepseek.com/v1`, `LLM_MODEL=deepseek-chat`
- **通义千问**: 用阿里云百炼平台的 OpenAI 兼容端点
- **Moonshot (Kimi)**: `LLM_BASE_URL=https://api.moonshot.cn/v1`
- **Ollama 本地**: `LLM_BASE_URL=http://localhost:11434/v1`, `LLM_MODEL=qwen2.5`

### Q: 为什么不用 MySQL/PostgreSQL？

SQLite 零配置，一个文件就是完整数据库，学习时不增加额外复杂度。SQLAlchemy 写的代码换数据库只需改一行配置（`DATABASE_URL`），不影响业务代码——这就是 ORM 的好处。

### Q: 怎么部署到服务器？

**开发环境**：本项目已提供 Docker Compose 方案，见上文 [Docker 开发部署](#docker-开发部署可选) 一节，适合 Win10 / Mac / Linux 一键启动。

**生产环境**还需要额外知识点（Nginx、HTTPS、进程管理）。学完本项目的代码后，下一步可以了解：

- 前端 `npm run build` 生成静态文件
- 后端用 Gunicorn + Uvicorn workers 生产运行
- 用 Nginx 做反向代理，同时提供前端静态文件和后端 API

---

## 下一步学习建议

1. **看懂全部代码**：每个文件都有中文注释，先整体读一遍
2. **动手改一改**：
  - 给对话增加"重命名"功能
  - 添加对话搜索功能
  - 让 AI 回复也显示耗时
  - 增加暗色模式切换
3. **添加新功能**：
  - 用户登录（JWT 认证）
  - 对话导出（Markdown 文件）
  - 多模型切换（在界面上选模型）
  - 对话分享链接

---

## 许可

本项目仅用于学习目的。