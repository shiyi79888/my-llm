from utils.llm import call_llm

def review_content(content):
    prompt = f"""
请检查并优化以下内容：
{content}

要求：
- 提升逻辑清晰度
- 修正错误
- 输出最终版本
"""

    return call_llm(prompt)
