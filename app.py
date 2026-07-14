import streamlit as st
from marketing_copy import generate_marketing_copy

st.set_page_config(
    page_title="AI 获客文案助手",
    page_icon="📣",
    layout="wide"
)

st.title("📣 AI 获客文案助手")
st.caption("输入产品信息、目标客户和平台，AI 帮你生成营销文案。")

with st.sidebar:
    st.header("使用说明")
    st.write("1. 输入产品/服务信息")
    st.write("2. 输入目标客户")
    st.write("3. 选择发布平台")
    st.write("4. 选择文案风格")
    st.write("5. 点击按钮生成文案")

    st.divider()

    platform = st.selectbox(
        "发布平台",
        ["小红书", "朋友圈", "抖音口播", "公众号", "电商商品描述"]
    )

    style = st.selectbox(
        "文案风格",
        ["种草吸引", "专业可信", "促销转化", "简洁直接"]
    )

st.subheader("产品 / 服务信息")
product_info = st.text_area(
    "请填写你的产品卖点、价格、优惠信息、适用人群等",
    height=220,
    placeholder="例如：我们提供 Python 零基础入门课程，原价299元，现在活动价199元，适合大学生、转行人群和编程初学者。"
)

st.subheader("目标客户")
target_customer = st.text_area(
    "请描述你的目标客户是谁，他们最关心什么",
    height=180,
    placeholder="例如：目标客户是想转行互联网的人，他们最关心是否容易学、有没有实战、价格贵不贵。"
)

if st.button("生成营销文案", type="primary"):
    if not product_info.strip() or not target_customer.strip():
        st.warning("请先填写产品信息和目标客户。")
    else:
        with st.spinner("AI 正在生成，请稍等..."):
            try:
                result = generate_marketing_copy(
                    product_info,
                    target_customer,
                    platform,
                    style
                )

                st.success("生成成功！")

                st.subheader("文案标题")
                st.info(result["title"])

                st.subheader("文案正文")
                st.text_area(
                    "你可以直接复制这段文案",
                    value=result["content"],
                    height=220
                )

                st.subheader("行动引导语")
                st.write(result["call_to_action"])

                st.subheader("关键词 / 标签")
                st.write(" / ".join(result["hashtags"]))

                st.subheader("发布建议")
                st.write(result["post_advice"])

            except Exception as e:
                st.error(f"出错了：{e}")