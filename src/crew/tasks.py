from crewai import Task
from src.crew.agents import info_agent, analyst_agent, editor_agent
from src.schemas.response import ResearchResponse

def create_tasks(topic: str, global_context: str) -> list[Task]:
    
    task_search = Task(
        description=f"围绕主题：【{topic}】开展联网深度搜索。必须找出最新的供应链动态、财报数字及相关变动的源头。过滤广告，提取结构化的 Markdown 事实碎片，并保留至少 3 个核心来源 URL。",
        expected_output="一份包含核心数字、供应链事件和原始链接的结构化情报初稿。每个事实后面必须附带来源 URL。",
        agent=info_agent
    )

    task_analyze = Task(
        description="审阅情报专员的初稿，进行严密的商业逻辑交叉验证。分析供应链变动背后的深层原因、潜在系统风险与间接影响。拒绝浮夸词汇，直奔硬核商业逻辑。【重要】必须原封不动地保留情报专员提供的所有来源 URL 链接，不得丢弃。",
        expected_output="一份逻辑严密、充满洞察深度的分析师商业底稿，末尾附带完整的来源 URL 列表。",
        agent=analyst_agent,
        context=[task_search]
    )

    task_edit = Task(
        description=f"【用户记忆偏好约束】\n{global_context}\n\n【执行动作】请将分析师的底稿进行最终剪裁与精美渲染。你必须将内容精准填入规定的结构中，并确保你的内容满足用户的记忆偏好！\n\n【极其关键】在 sources 字段中，你必须原封不动地填入情报专员搜索阶段提供的所有原始 URL 链接。如果找不到 URL，则使用搜索主题相关的权威网站链接（如官方投资者关系页面、SEC 文件等）。sources 字段绝对不允许为空列表！",
        expected_output="完全符合 Pydantic 响应模型结构的 JSON 格式化文本，其中 sources 字段必须包含至少 3 个有效的 URL。",
        agent=editor_agent,
        # 🔥 让主编同时看到搜索结果（含 URL）和分析底稿
        context=[task_search, task_analyze],
        # 🔥 绝杀：强制触发第 6 步"出口强校验"
        output_json=ResearchResponse 
    )

    return [task_search, task_analyze, task_edit]