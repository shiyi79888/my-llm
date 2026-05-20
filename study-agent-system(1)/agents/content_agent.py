from utils.llm import call_llm

def generate_content(task):
    prompt = f"""
根据以下任务结构，生成详细学习内容：
{task}

包括：
- 解题思路
- 示例
- 知识总结
"""

    return call_llm(prompt)
