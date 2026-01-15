from langchain_core.messages import HumanMessage
from agent import build_agent
from misc import read_int, read_mode


if __name__ == "__main__":
    agent = build_agent()
    mode = read_mode()

    a = read_int("Enter first integer: ")
    b = read_int("Enter second integer: ")

    op_text = {1: "Add", 2: "Multiply", 3: "Divide"}[mode]
    user_prompt = f"{op_text} {a} and {b}."

    out = agent.invoke(
        {
            "messages": [
                HumanMessage(
                    content=user_prompt
                    )
                ]
        }
    )

    for m in out["messages"]:
        m.pretty_print()
