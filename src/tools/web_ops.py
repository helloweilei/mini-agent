from .base import BaseTool
import requests
import json

class WebRequestTool(BaseTool):
    name = "web_request"
    description = '向指定 URL 发送 GET 请求。输入参数: {"url": "http://example.com"}'

    def execute(self, args: str) -> str:
        try:
            url = json.loads(args).get('url')
            if not url:
                return "错误: 'url' 参数是必需的。"
            response = requests.get(url, verify=False)
            response.raise_for_status()
            return response.text
        except Exception as e:
            return f"网络请求出错: {e}"
