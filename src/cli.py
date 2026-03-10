import argparse
from src.agent import Agent

def main():
    """
    启动 mini-agent 的命令行界面。
    """
    parser = argparse.ArgumentParser(description="A mini-agent CLI.")
    parser.add_argument("task", nargs="?", help="要执行的初始任务。", default=None)
    parser.add_argument("--max-steps", nargs="?", type=int, default=10, help="最大执行步骤数。")
    args = parser.parse_args()

    print("欢迎使用 mini-agent!")
    print("输入 'exit' 或 'quit' 退出。")

    try:
        agent = Agent()

        if args.task:
            agent.run(args.task, max_steps=args.max_steps)
        
        while True:
            try:
                user_input = input(">>> ")
                if user_input.lower() in ["exit", "quit"]:
                    break
                agent.run(user_input, max_steps=args.max_steps)
            except KeyboardInterrupt:
                print("\n再见！")
                break
    except Exception as e:
        print(f"初始化 Agent 时发生错误: {e}")

if __name__ == '__main__':
    main()
