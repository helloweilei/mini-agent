# mini-agent

一个基于 Python 的轻量级、可扩展的 Agent 框架，旨在通过 ReAct 模式与大型语言模型（LLM）进行交互来完成任务。

## ✨ 功能特性

- **命令行交互**: 通过 `main.py` 启动一个交互式命令行界面（CLI）。
- **ReAct 模式**: Agent 采用 `Thought -> Action -> Observation` 的循环模式，实现复杂的任务拆解和执行。
- **可插拔的 LLM**: 支持多种语言模型。当前已实现 MockLLM（用于测试）和 DeepSeek 的适配。
- **统一的工具规范**: 定义了清晰的工具基类（`BaseTool`），可以轻松扩展自定义工具。
- **预定义工具**: 内置了常用的文件操作（读、写、列出文件）和网络请求工具。
- **灵活配置**: 通过 `config.yaml` 文件管理 LLM provider、模型和 API key。

## 🚀 快速开始

### 1. 环境准备

- Python 3.8+

### 2. 克隆与安装

首先，克隆项目到本地（如果您是通过 git 管理）：

```bash
git clone <your-repo-url>
cd mini-agent
```

然后，安装项目所需的依赖：

```bash
pip install -r requirements.txt
```

### 3. 配置模型

在项目根目录下，有一个 `config.yaml` 文件。您需要配置要使用的 LLM。

例如，要使用 DeepSeek 模型，请按如下格式配置，并将 `api_key` 替换为您自己的密钥：

```yaml
llm:
  provider: "deepseek"
  model: "deepseek-chat" # 或者 "deepseek-coder"
  api_key: "YOUR_DEEPSEEK_API_KEY" # 在这里替换为你的 DeepSeek API key
```

如果您想在不消耗 token 的情况下进行测试，可以将 `provider` 设置为 `mock`：

```yaml
llm:
  provider: "mock"
  model: "mock-model"
  api_key: "..."
```

### 4. 运行 Agent

完成配置后，您可以通过以下命令启动 Agent：

**交互模式**: 
```bash
python main.py
```
启动后，Agent 会初始化并等待您输入任务。

**直接执行任务**:
```bash
python main.py "请帮我读取 README.md 文件的内容。"
```

您还可以通过 `--max-steps` 参数指定 Agent 执行的最大步骤数，以防止无限循环：

```bash
python main.py "一个需要很多步骤的复杂任务" --max-steps 15
```

## 🔧 扩展

### 添加新工具

1.  在 `src/tools/` 目录下创建一个新的 Python 文件（例如 `my_new_tool.py`）。
2.  在文件中定义一个继承自 `BaseTool` 的类。
3.  实现 `name`, `description` 和 `execute` 方法。
4.  在 `src/tools/__init__.py` 的 `get_tools` 函数中，将您的新工具实例化并添加到返回的字典中。

### 添加新 LLM

1.  在 `src/` 目录下创建一个新的适配器文件（例如 `src/some_llm_adapter.py`）。
2.  在文件中定义一个继承自 `BaseLLM` 的类，并实现 `chat` 方法。
3.  在 `src/llm.py` 的 `get_llm` 函数中，添加一个新的 `elif` 分支来处理您的新 `provider` 名称。
4.  更新 `config.yaml` 以使用您的新 LLM。
