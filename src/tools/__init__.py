from .base import BaseTool
from .file_ops import ReadFileTool, WriteFileTool, ListFilesTool
from .web_ops import WebRequestTool

def get_tools():
    """返回一个包含所有可用工具的字典。"""
    return {
        "read_file": ReadFileTool(),
        "write_file": WriteFileTool(),
        "web_request": WebRequestTool(),
        "list_files": ListFilesTool(),
    }

def get_tool_descriptions(tools):
    """返回格式化的工具描述字符串。"""
    return "\n".join([f"- {tool.name}: {tool.description}" for tool in tools.values()])
