import os
from mem0 import Memory
from src.config import settings

class MemoryManager:
    def __init__(self):
        # 1. 动态获取本地数据存储路径，确保落在安全的数据目录下
        db_path = os.path.join(os.getcwd(), "data", "mem0_db")
        
        # 2. 极致的 FinOps 与 100% 本地隐私物理断网配置
        config = {
            "vector_store": {
                "provider": "chroma",
                "config": {
                    "collection_name": "aegis_nexus_memory",
                    "path": db_path
                }
            },
            # 🧠 记忆归纳大脑：使用本地 Ollama（Gemma 4），绝不上云泄露隐私
            "llm": {
                "provider": "ollama",
                "config": {
                    # 精准对齐本地下载好的模型名
                    "model": "gemma4:e4b"
                }
            },
            # 🧠 向量化模型：使用本地轻量级的 sentence-transformers
            "embedder": {
                "provider": "huggingface",
                "config": {
                    "model": "sentence-transformers/all-MiniLM-L6-v2"
                }
            }
        }
        
        # 启动记忆引擎
        self.memory = Memory.from_config(config)

    def update_and_fetch_context(self, user_id: str, new_preference: str = None) -> str:
        """
        核心生命周期：静默写入新偏好，瞬间捞出所有老偏好
        """
        # 如果请求里带了新的偏好，立刻作为记忆存入 Chroma 向量库
        if new_preference:
            self.memory.add(new_preference, user_id=user_id, metadata={"app": "AegisNexus"})
        
        # 毫秒级捞出该用户所有的前世今生记忆 (已适配 Mem0 2.x 的 filters 语法)
        raw_history = self.memory.get_all(filters={"user_id": user_id})
        
        # 🛡️ 终极防爆装甲：智能剥离 Mem0 新老版本的返回外壳，防止 'str' object has no attribute 'get' 报错
        history_list = []
        if isinstance(raw_history, dict):
            # 新版本：剥开字典外壳，提取 results 或 memories 列表
            history_list = raw_history.get("results") or raw_history.get("memories") or []
        elif isinstance(raw_history, list):
            # 老版本：本身就是列表，直接接收
            history_list = raw_history
        
        if not history_list:
            return "用户偏好：未记录特殊偏好，请采用客观标准的专业研报格式输出。"
            
        # 组装记忆
        preferences = []
        for item in history_list:
            # 兼容不同层级的数据结构
            if isinstance(item, dict):
                pref_text = item.get("memory") or item.get("text")
            elif hasattr(item, "memory"):
                pref_text = item.memory
            else:
                pref_text = str(item) # 最后的兜底容错
                
            if pref_text:
                preferences.append(pref_text)
                
        # 组装成大模型无法拒绝的“护身符”提示词
        global_context = "【极其关键：以下是该用户的私人阅读偏好，你必须在排版时严格执行】\n" + "\n".join([f"- {p}" for p in preferences])
        return global_context

# 实例化单例，整个微服务共享这一个记忆大脑
memory_manager = MemoryManager()