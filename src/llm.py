import yaml
from abc import ABC, abstractmethod

class BaseLLM(ABC):
    """语言模型的抽象基类。"""
    @abstractmethod
    def chat(self, prompt: str) -> str:
        """向 LLM 发送一个 prompt 并获取回复。"""
        pass

class MockLLM(BaseLLM):
    """
    用于开发的 Mock LLM。
    它会打印 prompt 并返回一个固定的 ReAct 格式的响应。
    """
    def chat(self, prompt: str) -> str:
        print("\n--- MOCK LLM PROMPT ---")
        print(prompt)
        print("-------------------------\n")
        # 这是一个遵循 ReAct 格式的示例响应。
        # 你可以修改它来测试不同的场景。
        return '''Thought: 我需要读取 main.py 文件来了解项目的入口点。
Action: read_file
Action Input: {"path": "main.py"}'''

def get_llm():
    """用于获取已配置的 LLM 的工厂函数。"""
    try:
        with open("config.yaml", "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
    except FileNotFoundError:
        print("警告: config.yaml 未找到。将使用 MockLLM。")
        return MockLLM()

    provider = config.get("llm", {}).get("provider", "mock")

    if provider == "mock":
        return MockLLM()
    elif provider == "deepseek":
        from src.llm_adapter.deepseek import DeepSeekLLM
        llm_config = config.get("llm", {})
        return DeepSeekLLM(
            model=llm_config.get("model", "deepseek-chat"),
            api_key=llm_config.get("api_key")
        )
    else:
        raise ValueError(f"不支持的 LLM provider: {provider}")
