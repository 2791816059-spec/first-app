import streamlit as st
from PIL import Image

# ---------------------- 核心识别函数（模拟版） ----------------------
def ai_diagnose(uploaded_file):
    """
    模拟AI诊断函数（后续替换为真实识别逻辑）
    """
    return """
    ### 电路诊断结果：
    1. 检测到面包板第3列第5行接线松动（虚焊风险）
    2. 电源正负极接反（红色线应接VCC，黑色线接GND）
    3. LED灯引脚接线正确，无短路风险
    """

# ---------------------- 页面配置与交互 ----------------------
st.set_page_config(page_title="AI电类实训故障诊断", layout="wide")
st.title("🔧 AI电类实训故障诊断平台")
st.caption("上传面包板照片 → AI自动识别接线/虚焊/接反错误")

# 上传图片（修复width参数错误）
uploaded_file = st.file_uploader("上传实验板照片", type=["jpg", "png", "jpeg"])
if uploaded_file is not None:
    img = Image.open(uploaded_file)
    # 核心修复：用 use_container_width=True 替代 width="100%"
    st.image(img, caption="上传的实验板照片", use_container_width=True)

# 提交按钮
if st.button("🔍 AI诊断故障") and uploaded_file is not None:
    with st.spinner("AI正在分析电路..."):
        result = ai_diagnose(uploaded_file)
    st.subheader("📋 诊断结果")
    st.markdown(result)
