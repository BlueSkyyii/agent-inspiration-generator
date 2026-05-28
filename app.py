import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Agent灵感生成器", page_icon="🤖")
st.title("🤖 Agent灵感生成器")
st.write("输入一个场景，我会帮你生成一个Agent的设计思路")

scene = st.text_input("场景（例如：电商客服、学习陪练、旅行规划）", placeholder="比如：跨境电商客服")

api_key = st.text_input("你的DeepSeek API Key", type="password", help="去platform.deepseek.com获取")

if st.button("生成灵感") and scene:
    if not api_key:
        st.error("请先输入API Key")
    else:
        with st.spinner("AI正在思考..."):
            client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是一个AI Agent产品设计师，擅长构思有用的Agent。"},
                    {"role": "user", "content": f"请为【{scene}】场景设计一个AI Agent，说明它的核心功能、目标用户和一句话卖点。"}
                ],
                temperature=0.7
            )
            result = response.choices[0].message.content
            st.success("✨ 灵感来了：")
            st.write(result)

st.caption("提示：你也可以试试『帮我写情书』『做数学题』等任意场景")