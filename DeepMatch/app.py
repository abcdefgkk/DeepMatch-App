import streamlit as st
import requests

# ================= 核心配置 =================
DEEPSEEK_API_KEY = "sk-d0ba78aa7d624b6a9582312c160accf5"
DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"
MODEL_NAME = "deepseek-v4-pro"

st.set_page_config(page_title="DeepMatch Pro", layout="wide")

st.title("🧠 DeepMatch Pro | 全维战术精算中台")

# ================= 分析逻辑 =================
def analyze_intelligence(match_name, raw_data):
    sys_prompt = "你是国际顶尖的足球战术精算师。仅基于用户情报输出研判报告。"
    user_prompt = f"""
【分析标的】：{match_name}
【原始情报】：{raw_data}

请严格按以下 Markdown 格式输出：
### 📊 基本面与高阶数据对抗
(分析纸面实力差距)
### ♟️ 战术沙盘与关键胜负手
(分析阵型与胜负手)
### 📉 亚洲盘口与资金嗅探
(解读盘口趋势)
### 🎬 比赛剧本推演
(预测比赛宏观进程)
### 🎯 终局精算与投资建议
* **预测置信度**：(1-5星)
* **最大风险点**：(一句话)
* **赛事风向**：(结论)
* **精算比分**：(比分)
"""
    try:
        res = requests.post(
            DEEPSEEK_API_URL,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {DEEPSEEK_API_KEY}"},
            json={"model": MODEL_NAME, "messages": [{"role": "system", "content": sys_prompt}, {"role": "user", "content": user_prompt}], "temperature": 0.25},
            timeout=60
        )
        return res.json()['choices'][0]['message']['content']
    except Exception as e:
        return f"❌ 引擎异常: {e}"

# ================= 页面布局 =================
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 步骤一：输入情报")
    match_name = st.text_input("赛事名称 (如: 皇马vs拜仁)")
    raw_data = st.text_area("粘贴搜集到的情报:", height=400)
    if st.button("⚙️ 启动精算推演"):
        if not match_name or len(raw_data) < 20:
            st.warning("请填入完整情报！")
        else:
            with st.spinner("正在解码战术数据..."):
                report = analyze_intelligence(match_name, raw_data)
                st.session_state.report = report

with col2:
    st.subheader("📤 步骤二：精算报告")
    if 'report' in st.session_state:
        st.markdown(st.session_state.report)