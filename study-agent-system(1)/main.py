from agents.task_agent import parse_task
from agents.content_agent import generate_content
from agents.review_agent import review_content

def run_system(user_input):
    print("🧠 任务解析中...")
    task = parse_task(user_input)

    print("✍️ 内容生成中...")
    content = generate_content(task)

    print("🔍 评估优化中...")
    final_result = review_content(content)

    return final_result

if __name__ == "__main__":
    user_input = input("请输入你的学习任务：")
    result = run_system(user_input)

    print("\n✅ 最终结果：\n")
    print(result)
