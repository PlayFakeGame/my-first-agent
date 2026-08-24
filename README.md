# my-first-agent

我的第一个 AI Agent 学习项目，用来练习 GitHub 工作流。

## 功能

- 一个简单的命令行对话 Agent
- **演示模式**（默认）：无需 API Key，可直接运行
- **AI 模式**（可选）：设置 `OPENAI_API_KEY` 后调用 OpenAI

## 快速开始

```bash
# 1. 进入项目目录
cd my-first-agent

# 2. 运行 Agent
python main.py

# 3. （可选）启用 AI 模式
pip install openai
set OPENAI_API_KEY=你的密钥   # Windows CMD
# 或 PowerShell: $env:OPENAI_API_KEY="你的密钥"
python main.py
```

## 学习记录

- [x] 创建 GitHub 仓库
- [x] 本地编写第一个 Agent
- [ ] 第一次 git commit & push
- [ ] 第一次 Pull Request

## 作者

PlayFake Game
