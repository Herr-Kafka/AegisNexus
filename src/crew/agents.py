import os
from crewai import Agent, LLM
from crewai_tools import TavilySearchTool
from src.config import settings

# 1. 联网搜索工具配置（强制注入环境变量，Tavily 底层会自动读取）
os.environ["TAVILY_API_KEY"] = settings.TAVILY_API_KEY
tavily_tool = TavilySearchTool()

# 2. 云端 Llama-3.1-8B-Instruct (情报专员：主攻工具调用与提炼)
# 注意：HuggingFace 已迁移到 Inference Providers 架构，必须指定 provider
cloud_8b_llm = LLM(
    model="huggingface/featherless-ai/meta-llama/Llama-3.1-8B-Instruct",
    api_key=settings.HUGGINGFACEHUB_API_TOKEN
)

# 3. 云端 Llama-3.1-70B-Instruct (分析师：主攻重型逻辑推演)
cloud_70b_llm = LLM(
    model="huggingface/featherless-ai/meta-llama/Llama-3.1-70B-Instruct",
    api_key=settings.HUGGINGFACEHUB_API_TOKEN
)

# 4. 本地 Mac 端侧大模型 (主编：死守 16GB 内存红线，负责隐私与排版)
local_gemma_llm = LLM(
    model="ollama/gemma4:e4b", 
    base_url=settings.OLLAMA_BASE_URL
)

# ==========================================
# Agent 角色与脑力实例化
# ==========================================

info_agent = Agent(
    role="半导体与科技业情报专员",
    goal="利用搜索引擎进行全网深度地毯式检索，清洗噪音，提炼出高纯度的核心事实与链接",
    backstory="你是一名拥有顶级信息检索能力的行业情报员。你能从海量废话网页中瞬间摘取关键财报数字与供应链事实。",
    tools=[tavily_tool],
    llm=cloud_8b_llm,
    verbose=True
)

analyst_agent = Agent(
    role="华尔街资深科技产业分析师",
    goal="对情报专员提炼的事实进行极其硬核的商业逻辑交叉验证与深度推演",
    backstory="你拥有700亿参数级别算力支持的超级大脑。你不仅看表面数据，更能推演出台积电产能对英伟达、甚至对整个科技板块的间接传导链条。",
    llm=cloud_70b_llm,
    verbose=True
)

editor_agent = Agent(
    role="首席研报交付主编",
    goal="结合分析师的硬核底稿和用户的全局个性化偏好，完成最终交付物的格式裁剪与精美渲染",
    backstory="你运行在本地安全环境中。你最大的特点是‘绝对服从指令’。你会死守用户的隐私，并严格按照用户的阅读习惯调整报告格式。",
    llm=local_gemma_llm,
    verbose=True
)