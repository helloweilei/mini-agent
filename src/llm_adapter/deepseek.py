from openai import OpenAI
from src.llm import BaseLLM

class DeepSeekLLM(BaseLLM):
    """DeepSeek LLM 的适配器。"""
    def __init__(self, model: str, api_key: str, base_url: str = "https://api.deepseek.com"):
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        self.model = model

    def chat(self, prompt: str) -> str:
        """使用 DeepSeek API 获取聊天回复。"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1024, # 您可以根据需要调整
                temperature=0.7, # 您可以根据需要调整
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"调用 DeepSeek API 时出错: {e}"
