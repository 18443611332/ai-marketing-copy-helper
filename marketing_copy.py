import os
import json
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from prompts import SYSTEM_PROMPT

load_dotenv(override=True)


def get_config():
    api_key = os.getenv("OPENAI_API_KEY") or st.secrets.get("OPENAI_API_KEY", "")
    base_url = os.getenv("OPENAI_BASE_URL") or st.secrets.get("OPENAI_BASE_URL", "https://api.deepseek.com")
    model_name = os.getenv("OPENAI_MODEL") or st.secrets.get("OPENAI_MODEL", "deepseek-v4-flash")
    return api_key, base_url, model_name


def extract_json(text):
    text = text.strip()

    if text.startswith("```"):
        text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    start = text.find("{")
    end = text.rfind("}") + 1

    if start != -1 and end != 0:
        json_text = text[start:end]
        return json.loads(json_text)

    raise ValueError("AI 返回的内容不是有效 JSON。")


def generate_marketing_copy(product_info, target_customer, platform, style):
    api_key, base_url, model_name = get_config()

    if not api_key:
        raise ValueError("没有读取到 OPENAI_API_KEY，请检查本地 .env 或 Streamlit Secrets。")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
        timeout=120,
        max_retries=2
    )

    user_prompt = f"""
产品/服务信息：
{product_info}

目标客户：
{target_customer}

发布平台：
{platform}

文案风格：
{style}

请根据以上信息输出一个 JSON 对象。
不要输出解释，不要输出 markdown，不要输出 JSON 以外的任何内容。

JSON 格式必须严格如下：
{{
  "title": "文案标题",
  "content": "文案正文",
  "call_to_action": "行动引导语",
  "hashtags": ["标签1", "标签2", "标签3"],
  "post_advice": "发布建议"
}}
"""

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7
    )

    result_text = response.choices[0].message.content.strip()
    result_json = extract_json(result_text)

    return {
        "title": result_json.get("title", ""),
        "content": result_json.get("content", ""),
        "call_to_action": result_json.get("call_to_action", ""),
        "hashtags": result_json.get("hashtags", []),
        "post_advice": result_json.get("post_advice", "")
    }