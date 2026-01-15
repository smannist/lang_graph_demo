from typing_extensions import List, Dict, Literal
from langchain.messages import SystemMessage
from langchain_core.runnables import Runnable
from langchain_core.messages import BaseMessage, AIMessage, ToolMessage
from langchain_core.tools import BaseTool
from states import MessagesState


ModelWithTools = Runnable[List[BaseMessage], AIMessage]
ToolsByName = Dict[str, BaseTool]


def llm_call(state: Dict, model_with_tools: ModelWithTools):
    """LLM decides whether to call a tool or not"""

    return {
        "messages": [
            model_with_tools.invoke(
                [
                    SystemMessage(
                        content="You are a helpful assistant tasked with performing arithmetic on a set of inputs."
                    )
                ]
                + state["messages"]
            )
        ],
        "llm_calls": state.get("llm_calls", 0) + 1
    }


def tool_node(state: Dict, tools_by_name: ToolsByName):
    """Performs the tool call"""

    result = []
    for tool_call in state["messages"][-1].tool_calls:
        tool = tools_by_name[tool_call["name"]]
        observation = tool.invoke(tool_call["args"])
        result.append(
            ToolMessage(
                content=observation, tool_call_id=tool_call["id"]
            )
        )

    return { "messages": result }


def should_continue(state: MessagesState) -> Literal["tool_node", "end"]:
    last_message = state["messages"][-1]

    if last_message.tool_calls:
        return "tool_node"

    return "end"
