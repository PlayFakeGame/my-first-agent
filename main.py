"""
my-first-agent - 我的第一个 AI Agent 学习项目

这是一个最简单的对话 Agent 示例：
- 默认「演示模式」：不调用任何 API，用固定规则回复
- 进阶模式：设置 OPENAI_API_KEY 环境变量后，可调用 OpenAI API
"""

import os
import sys


def demo_reply(user_input: str) -> str:
    """演示模式：用简单规则回复，不需要 API Key。"""
    text = user_input.strip().lower()

    if text in {"你好", "hello", "hi"}:
        return "你好！我是 my-first-agent，你的第一个 AI Agent 项目 🎉"
    if "github" in text:
        return "恭喜！你已经把第一个项目推送到 GitHub 了。"
    if text in {"退出", "exit", "quit", "q"}:
        return "__EXIT__"

    return f"【演示模式】你说的是：{user_input}\n（提示：设置 OPENAI_API_KEY 后可切换到真实 AI 回复）"


def ai_reply(user_input: str) -> str:
    """进阶模式：调用 OpenAI API（需要安装 openai 并设置 API Key）。"""
    try:
        from openai import OpenAI
    except ImportError:
        return "请先安装依赖：pip install openai"

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return demo_reply(user_input)

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "你是一个友好的学习助手，回答简洁。"},
            {"role": "user", "content": user_input},
        ],
    )
    return response.choices[0].message.content or "（无回复）"


def main() -> None:
    use_ai = bool(os.getenv("OPENAI_API_KEY"))
    mode = "AI 模式" if use_ai else "演示模式"

    print("=" * 40)
    print("  my-first-agent 已启动")
    print(f"  当前：{mode}")
    print("  输入「退出」结束对话")
    print("=" * 40)

    while True:
        user_input = input("\n你: ").strip()
        if not user_input:
            continue

        reply = ai_reply(user_input) if use_ai else demo_reply(user_input)

        if reply == "__EXIT__":
            print("Agent: 再见，继续加油学习 GitHub！")
            break

        print(f"Agent: {reply}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n已退出。")
        sys.exit(0)
