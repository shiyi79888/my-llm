from utils.llm import call_llm

def parse_task(user_input):
    prompt = f"""
你是一个任务解析助手，请将以下学习任务拆解成结构化步骤：
{user_input}

输出格式：
1. 任务目标
2. 涉及知识点
3. 解题步骤
"""

    return call_llm(prompt)
