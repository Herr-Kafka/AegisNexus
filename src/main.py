import json
from fastapi import FastAPI, HTTPException
from src.schemas.request import ResearchRequest
from src.schemas.response import ResearchResponse
from src.memory.mem_manager import memory_manager
from src.crew.pipeline import run_aegis_pipeline

# 实例化大门
app = FastAPI(
    title="AegisNexus 🛡️ 云边异构多智能体系统", 
    description="极致隐私保护与极限算力融合的 FinOps 范本",
    version="2.0"
)

# 开放接客端口：POST 请求
@app.post("/api/v1/research", response_model=ResearchResponse)
def execute_research_workflow(payload: ResearchRequest):
    """
    三大阶段，七个标准动作的核心调度场
    注意：这里使用普通的 def 而不是 async def。
    因为 CrewAI 的 kickoff 是同步的高耗时阻塞操作，FastAPI 会极度聪明地把它扔进底层的独立线程池里跑，绝对不会卡死你的主服务！
    """
    try:
        print(f"\n🚀 [阶段一] 大门安检通过。正在唤醒 {payload.user_id} 的本地记忆档案...")
        
        # 提取参数
        user_id = payload.user_id
        topic = payload.topic
        new_pref = payload.new_preference
        
        # 本地 SQLite 中毫秒级提取记忆
        global_context = memory_manager.update_and_fetch_context(user_id, new_pref)
        print(f"🧠 [记忆注入] 成功提取全局偏好约束。")
        
        # 🏭 阶段二：云边多智能体流水线调度
        print(f"☁️ [阶段二] CrewAI 云边兵团集结完毕，对准目标【{topic}】，点火启动！")
        raw_output = run_aegis_pipeline(topic, global_context)
        
        # 📦 阶段三：出口强校验与格式化交付
        print(f"📦 [阶段三] 任务执行完毕。开始 Pydantic 出口强校验...")
        
        # 因为在 tasks.py 里我们绑定了 output_json=ResearchResponse
        # CrewAI 正常情况下会把解析好的字典放在 json_dict 里
        if hasattr(raw_output, 'json_dict') and raw_output.json_dict:
            print("✅ 完美契约交付！返回 HTTP 200。")
            return raw_output.json_dict
        
        # 降级处理：如果 Gemma 4 在端侧抽风，只返回了原生的文本 JSON 字符串
        if hasattr(raw_output, 'raw'):
            try:
                clean_json = json.loads(raw_output.raw)
                print("✅ 降级解析成功！返回 HTTP 200。")
                return clean_json
            except json.JSONDecodeError:
                raise ValueError(f"端侧模型未能严格遵守 JSON 格式输出，系统拒收。返回原件：{raw_output.raw}")
        
        raise ValueError("无法从 CrewAI 提取有效输出。")
            
    except Exception as e:
        print(f"❌ 系统崩溃拦截：{str(e)}")
        raise HTTPException(status_code=500, detail=f"AegisNexus 运行异常: {str(e)}")

# 启动引擎命令
if __name__ == "__main__":
    import uvicorn
    # 注意路径：src.main:app
    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)