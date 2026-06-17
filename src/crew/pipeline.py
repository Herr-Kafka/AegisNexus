from crewai import Crew, Process
from src.crew.agents import info_agent, analyst_agent, editor_agent
from src.crew.tasks import create_tasks

def run_aegis_pipeline(topic: str, global_context: str):
    # 动态生成挂载了用户偏好的任务链
    tasks = create_tasks(topic, global_context)
    
    # 组装严密的工业流水线
    crew = Crew(
        agents=[info_agent, analyst_agent, editor_agent],
        tasks=tasks,
        process=Process.sequential,  # 强制要求按顺序执行：搜索 -> 分析 -> 渲染
        verbose=True
    )
    
    # 💥 点火启动！
    result = crew.kickoff()
    return result