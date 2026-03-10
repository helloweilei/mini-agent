from abc import ABC, abstractmethod

class BaseTool(ABC):
    """工具的抽象基类。"""
    name: str
    description: str

    @abstractmethod
    def execute(self, args: str) -> str:
        """执行工具。"""
        pass

    def __str__(self):
        return f"{self.name}: {self.description}"
