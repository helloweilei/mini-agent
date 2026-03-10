import re
from src.llm import get_llm
from src.tools import get_tools, get_tool_descriptions

class Agent:
    def __init__(self):
        self.llm = get_llm()
        self.tools = get_tools()
        self.tool_descriptions = get_tool_descriptions(self.tools)
        print("Agent 已初始化, 请输入您的任务：")

    def run(self, task: str, max_steps: int = 10):
        """
        执行一个任务，通过 ReAct 循环与 LLM 交互。
        """
        print(f"\n接收到任务: {task}")
        
        # 初始的 prompt 不包含任何历史
        full_prompt = self._create_prompt(task)
        
        for i in range(max_steps):
            print(f"\n--- 第 {i+1} 步 ---")

            # 1. 从 LLM 获取响应
            print("--- 正在请求 LLM ---")
            llm_response = self.llm.chat(full_prompt)
            # print(f"--- LLM 响应 ---\n{llm_response}")

            # 2. 解析响应
            _thought, action, action_input = self._parse_response(llm_response)

            # 将 LLM 的原始响应（包含 thought）添加到 prompt 历史中
            full_prompt += f"\n{llm_response}"
            
            # 3. 如果有动作则执行，否则认为任务完成
            if action and action_input:
                print(f"--- 执行工具: {action} ---")
                try:
                    if action not in self.tools:
                        raise KeyError(f"未知的工具 '{action}'")
                    
                    result = self.tools[action].execute(action_input)
                    observation = f"\nObservation: {result}"
                    print(f"--- 观察结果 ---\n{result}")
                    
                    # 将观察结果添加到 prompt 历史中
                    full_prompt += observation

                except Exception as e:
                    error_msg = f"执行工具时出错: {e}"
                    observation = f"\nObservation: {error_msg}"
                    print(error_msg)
                    full_prompt += observation
            else:
                print("\n--- 任务完成, 执行结果如下 ---", "\n", llm_response)
                # 最终答案就是 LLM 最后一次不带 Action 的响应
                # llm_response 已经打印过了，所以这里直接返回
                return

        print("\n--- 已达到最大执行步数 ---")

    def _parse_response(self, response: str) -> tuple[str | None, str | None, str | None]:
        """从 LLM 响应中解析出 Thought, Action 和 Action Input。"""
        thought_match = re.search(r"Thought: (.*)", response)
        thought = thought_match.group(1).strip() if thought_match else None

        action_match = re.search(r"Action: (.*)", response)
        action = action_match.group(1).strip() if action_match else None

        # 使用 re.DOTALL 让 `.` 匹配包括换行在内的任何字符
        action_input_match = re.search(r"Action Input: (.*)", response, re.DOTALL)
        action_input = action_input_match.group(1).strip() if action_input_match else None
        
        return thought, action, action_input

    def _create_prompt(self, task: str) -> str:
        """为 LLM 创建初始 prompt。"""
        return f'''你是一个能干的助手，可以使用工具来完成任务。

        可用工具列表:
        {self.tool_descriptions}

        请严格按照以下格式进行思考和行动：
        Thought: 描述你的思考过程。
        Action: 你要执行的动作，必须是 [{', '.join(self.tools.keys())}] 中的一个。
        Action Input: 执行动作所需的输入，必须是 JSON 格式。

        如果任务已经完成，直接给出最终答案。

        开始!

        任务: {task}
        '''
