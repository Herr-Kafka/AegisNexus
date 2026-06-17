import streamlit as st
import requests

# ==========================================
# 1. 页面全局配置与 UI 样式
# ==========================================
st.set_page_config(page_title="AegisNexus", page_icon="🛡️", layout="wide")
# 后端 FastAPI 引擎的地址
API_URL = "http://127.0.0.1:8000/api/v1/research"

st.title("🛡️ AegisNexus 云边异构中控台")
st.markdown("极致隐私保护与极限算力融合的 FinOps 范本 —— **让 16GB Mac 爆发出百万级研报生产力**。")

# ==========================================
# 2. 侧边栏：记忆与身份金库
# ==========================================
with st.sidebar:
    st.header("👤 身份与记忆控制台")
    user_id = st.text_input("研发代号 (User ID)", value="investor_007")
    new_preference = st.text_area(
        "动态偏好注入 (New Preference)", 
        placeholder="例如：分析结果必须包含具体的数字支撑，并使用极简风格排版。",
        help="你的每一次输入都会被 Mem0 引擎加密记录在本地 SQLite 中，绝不上云。"
    )
    st.info("🔒 状态：本地隐私隔离网闸已开启")

# ==========================================
# 3. 主操作区：战术目标下发
# ==========================================
st.subheader("🎯 设定调研目标")
topic = st.text_input(
    "请输入需要多智能体深度推演的商业/科技主题：", 
    placeholder="例如：英伟达最新一季度的供应链风险"
)

# ==========================================
# 4. 点火发射与结果渲染
# ==========================================
if st.button("🚀 点火！启动 CrewAI 混合兵团", type="primary"):
    if not topic:
        st.warning("⚠️ 滴滴滴！目标不可为空，请先输入调研主题！")
    else:
        # 组装发给 FastAPI 的契约数据
        payload = {
            "user_id": user_id,
            "topic": topic,
            "new_preference": new_preference if new_preference else None
        }

        # 启动炫酷的加载动画
        with st.spinner("🏭 流水线满负荷运转中...\n\n 1️⃣ [本地] Mem0 提取偏好\n 2️⃣ [云端] Llama-8B 联网搜索\n 3️⃣ [云端] Llama-70B 重型推演\n 4️⃣ [本地] Gemma-4 隐私排版"):
            try:
                # 阻塞等待后端返回（给 Agent 留足 5 分钟超时时间）
                response = requests.post(API_URL, json=payload, timeout=300)
                
                if response.status_code == 200:
                    data = response.json()
                    st.success("✅ 研报交付完毕！已通过 Pydantic 强校验契约。")
                    
                    # --- 开始精美渲染 JSON 数据 ---
                    st.header("📑 高管摘要 (Executive Summary)")
                    st.info(data.get("executive_summary", "无摘要"))
                    
                    # 使用左右两列结构让排版更紧凑高级
                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("💡 核心商业洞察")
                        for insight in data.get("key_insights", []):
                            st.markdown(f"- {insight}")
                            
                    with col2:
                        st.subheader("⚠️ 潜在风险警告")
                        for risk in data.get("risk_warnings", []):
                            st.markdown(f"- {risk}")
                            
                    st.divider()
                    st.subheader("🔗 情报追溯源 (Sources)")
                    for source in data.get("sources", []):
                        st.markdown(f"📍 [{source}]({source})")
                        
                else:
                    st.error(f"❌ 后端处理崩溃！状态码: {response.status_code}")
                    st.write(response.text)
                    
            except requests.exceptions.ConnectionError:
                st.error("🚨 无法连接到后端引擎！老哥，你是不是忘了开 `uvicorn`？")
            except Exception as e:
                st.error(f"🚨 发生未知严重错误: {str(e)}")