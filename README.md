# 🛡️ AegisNexus — 云边异构多智能体研报系统

> **极致隐私保护 × 极限算力融合 × FinOps 成本优化**
>
> 在 16GB MacBook Air 上，用三个 AI Agent 协同完成从"联网搜索 → 深度推演 → 隐私排版"的全链路研报生产。

![Dashboard Overview](assets/aegisnexus_dashboard_overview.png)
![Insights & Risks](assets/aegisnexus_insights_and_risks.png)

---

## 📋 项目简介

AegisNexus 是一个**云边协同的多智能体（Multi-Agent）商业研报自动化系统**。它将云端大模型的强大推理能力与本地端侧模型的隐私安全优势有机融合，通过 CrewAI 编排三个角色分工明确的 AI Agent，实现从用户输入主题到交付结构化研报的全流程自动化。

### 🎯 核心解决的问题

- **隐私困境**：传统 AI 研报方案要求将用户偏好和敏感数据全部上传至云端，存在数据泄露风险。
- **算力困境**：纯本地部署受限于设备性能，无法调用大参数模型进行深度推理。
- **成本困境**：全量使用商业 API（GPT-4 等）成本高昂，不适合个人或小团队高频使用。

### 💡 AegisNexus 的解决方案

采用 **"云边异构"** 架构 —— 将任务按敏感程度智能分配：

| 执行位置 | Agent 角色 | 模型 | 职责 |
| :--- | :--- | :--- | :--- |
| ☁️ 云端 | 情报专员 | Llama-3.1-8B | 联网搜索 + 事实提炼 |
| ☁️ 云端 | 产业分析师 | Llama-3.1-70B | 商业逻辑推演 + 交叉验证 |
| 🏠 本地 | 首席主编 | Gemma 4 (Ollama) | 用户偏好注入 + 隐私排版 |

> ⚠️ **安全承诺**：敏感数据（用户偏好、阅读习惯）始终留在本地数据库，绝不上云。

---

## 🏗️ 系统架构

```text
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit 前端 (app.py)                   │
│              用户身份 / 偏好注入 / 研报可视化渲染              │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP POST /api/v1/research
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                FastAPI 后端 (src/main.py)                    │
│         请求校验 → 记忆提取 → 流水线调度 → 出口强校验         │
│                                                             │
│  ┌──────────────┐    ┌────────────────────────────────────┐ │
│  │ Mem0 记忆引擎 │    │     CrewAI Sequential Pipeline     │ │
│  │              │    │                                    │ │
│  │  ChromaDB    │    │  Agent 1 ──► Agent 2 ──► Agent 3   │ │
│  │  (本地向量库) │    │  情报专员    分析师      主编       │ │
│  │              │    │  Llama-8B   Llama-70B   Gemma 4    │ │
│  │  Ollama LLM  │    │  ☁️ Cloud    ☁️ Cloud    🏠 Local   │ │
│  │  (本地推理)   │    │                                    │ │
│  └──────────────┘    └────────────────────────────────────┘ │
│                                                             │
│              Pydantic 强校验契约 (schemas/)                   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🛠️ 技术栈

| 层级 | 技术 | 用途 |
| :--- | :--- | :--- |
| **前端** | Streamlit | 交互式研报可视化中控台 |
| **后端** | FastAPI + Uvicorn | RESTful API 服务，异步线程池调度 |
| **多智能体编排** | CrewAI | 三 Agent 顺序流水线，任务链上下文传递 |
| **联网搜索** | Tavily Search API | 实时全网检索，过滤噪音 |
| **云端推理** | HuggingFace Inference + LiteLLM | Llama-3.1-8B / 70B 云端推理路由 |
| **本地推理** | Ollama (Gemma 4) | 端侧隐私排版，16GB 内存友好 |
| **记忆系统** | Mem0 + ChromaDB | 用户偏好向量化存储，毫秒级检索 |
| **向量化** | sentence-transformers | 本地轻量级 Embedding 模型 (all-MiniLM-L6-v2) |
| **数据契约** | Pydantic v2 | 入口请求校验 + 出口响应强制类型约束 |
| **配置管理** | pydantic-settings | 环境变量集中管理，敏感信息隔离 |

---

## 📂 项目结构

```text
AegisNexus/
├── app.py                      # Streamlit 前端入口
├── requirements.txt            # Python 依赖清单
├── .env                        # 环境变量（API Keys，不入库）
├── .gitignore
│
├── src/
│   ├── main.py                 # FastAPI 后端主入口 + 三阶段调度
│   ├── config.py               # Pydantic Settings 全局配置
│   │
│   ├── crew/
│   │   ├── agents.py           # 三大 Agent 定义（LLM 绑定 + 角色设定）
│   │   ├── tasks.py            # 任务链定义（搜索 → 分析 → 编辑）
│   │   └── pipeline.py         # CrewAI Crew 组装与 kickoff 调度
│   │
│   ├── memory/
│   │   └── mem_manager.py      # Mem0 记忆引擎封装（读写用户偏好）
│   │
│   └── schemas/
│       ├── request.py          # 入口请求契约 (ResearchRequest)
│       └── response.py         # 出口响应契约 (ResearchResponse)
│
├── data/
│   └── mem0_db/                # ChromaDB 本地向量数据库（自动生成）
│
└── assets/
    ├── aegisnexus_dashboard_overview.png
    └── aegisnexus_insights_and_risks.png
```

---

## 🚀 快速启动

### 前置要求

- **Python** 3.11+
- **Ollama**（已安装并运行，需下载 `gemma4:e4b` 模型）
- **HuggingFace API Token**（需有 Inference Providers 权限）
- **Tavily API Key**（用于联网搜索）

### 1. 克隆项目并安装依赖

```bash
git clone https://github.com/your-username/AegisNexus.git
cd AegisNexus
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. 配置本地模型

```bash
# 确保 Ollama 服务已运行
ollama serve

# 下载端侧模型（约 5GB，适配 16GB 内存 Mac）
ollama pull gemma4:e4b
```

### 3. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 填入你的 API Keys
```

`.env` 文件格式样例：

```env
TAVILY_API_KEY="tvly-your-tavily-api-key"
HUGGINGFACEHUB_API_TOKEN=hf_your_huggingface_token
OLLAMA_BASE_URL="http://localhost:11434"
OTEL_SDK_DISABLED="true"
```

### 4. 启动后端引擎

```bash
uvicorn src.main:app --reload
# ✅ 服务运行在 http://127.0.0.1:8000
```

### 5. 启动前端控制台

```bash
# 新开一个终端窗口
streamlit run app.py
# ✅ 前端运行在 http://localhost:8501
```

---

## 🔄 工作流程

```text
用户输入主题（如"英伟达供应链风险"）
       │
       ▼
[阶段一] 本地记忆提取
       │  Mem0 从 ChromaDB 中毫秒级检索该用户的历史偏好
       ▼
[阶段二] 云边多智能体流水线
       │
       ├─ Step 1: 情报专员 (Llama-8B ☁️)
       │     └─ 调用 Tavily 联网搜索，提炼核心事实 + 来源 URL
       │
       ├─ Step 2: 产业分析师 (Llama-70B ☁️)
       │     └─ 交叉验证事实，推演深层商业逻辑与风险传导
       │
       └─ Step 3: 首席主编 (Gemma 4 🏠)
             └─ 注入用户偏好，裁剪排版，输出结构化 JSON
       │
       ▼
[阶段三] 出口强校验
       │  Pydantic 强制校验 JSON 结构，不合格则降级解析
       ▼
Streamlit 精美渲染交付
```

---

## ✨ 项目亮点

### 🔐 隐私优先的云边分离架构

- 用户偏好、阅读习惯等敏感数据 **100% 本地存储**（ChromaDB + SQLite）。
- 记忆归纳和最终排版使用**本地 Ollama 模型**，物理断网级隐私保护。
- 仅将脱敏的公开主题发送至云端进行搜索和分析。

### 🧠 带记忆的个性化体验

- 基于 Mem0 实现**跨会话持久记忆**，用户偏好自动积累。
- 每次调研自动注入历史偏好约束，研报风格随用户使用逐渐个性化。

### 💰 FinOps 极致成本优化

- 云端模型使用 HuggingFace **免费** Inference Providers（Llama 开源模型）。
- 本地推理使用 Ollama **零成本**运行 Gemma 4。
- 整体方案 API 调用费用趋近于 **$0**。

### 🔗 强类型契约驱动开发

- 入口（`ResearchRequest`）和出口（`ResearchResponse`）均使用 Pydantic v2 强制校验。
- 避免 LLM 输出格式漂移导致的前端崩溃。

---

## 📄 API 文档

启动后端后访问 **http://127.0.0.1:8000/docs** 查看自动生成的 Swagger 文档。

### `POST /api/v1/research`

**请求体 (Request Body)：**

```json
{
  "user_id": "investor_007",
  "topic": "英伟达最新一季度的供应链风险",
  "new_preference": "分析结果必须包含具体的数字支撑"
}
```

**响应体 (Response Body)：**

```json
{
  "executive_summary": "高管摘要内容...",
  "key_insights": ["洞察1: ...", "洞察2: ..."],
  "risk_warnings": ["风险1: ...", "风险2: ..."],
  "sources": ["https://...", "https://..."]
}
```

---

## ⚠️ 注意事项

- HuggingFace 免费额度有月度限制，如耗尽可切换至 [Groq](https://console.groq.com)（免费）。
- 首次运行需下载 `sentence-transformers/all-MiniLM-L6-v2` 模型（约 90MB，系统会自动触发下载）。
- 确保 Ollama 服务在启动后端前已运行（`ollama serve`）。

---

## 📜 License

本项目基于 MIT License 开源。

---

<p align="center">
  <b>AegisNexus</b> — 让每一台 Mac 都成为你的私人研报工厂 🏭
</p>
