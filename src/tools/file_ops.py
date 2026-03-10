from .base import BaseTool
import os
import json

class ReadFileTool(BaseTool):
    name = "read_file"
    description = '读取文件内容。输入参数: {"path": "文件路径"}'

    def execute(self, args: str) -> str:
        try:
            path = json.loads(args).get('path')
            if not path:
                return "错误: 'path' 参数是必需的。"
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"错误: 文件未找到 {path}"
        except Exception as e:
            return f"读取文件时出错: {e}"

class WriteFileTool(BaseTool):
    name = "write_file"
    description = '向文件写入内容。输入参数: {"path": "文件路径", "content": "要写入的内容"}'

    def execute(self, args: str) -> str:
        try:
            args_dict = json.loads(args)
            path = args_dict.get('path')
            content = args_dict.get('content')
            if not path or content is None:
                return "错误: 'path' 和 'content' 参数是必需的。"
            
            os.makedirs(os.path.dirname(path), exist_ok=True)

            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"成功写入文件 {path}。"
        except Exception as e:
            return f"写入文件时出错: {e}"

class ListFilesTool(BaseTool):
    name = "list_files"
    description = '列出目录下的所有文件。输入参数: {"path": "目录路径"}'

    def execute(self, args: str) -> str:
        try:
            path = json.loads(args).get('path')
            if not path:
                return "错误: 'path' 参数是必需的。"
            files = os.listdir(path)
            return json.dumps(files, indent=2, ensure_ascii=False)
        except Exception as e:
            return f"列出文件时出错: {e}"
