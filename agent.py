from langgraph.graph import StateGraph, START, END

from model import get_model
from nodes import llm_call, tool_node, should_continue
from tools import add, divide, multiply
from states import MessagesState


def build_agent():
    tools = [add, divide, multiply]
    tools_by_name = {t.name: t for t in tools}

    model = get_model()
    model_with_tools = model.bind_tools(tools)


    def llm_node(state: MessagesState) -> MessagesState:
        return llm_call(state, model_with_tools)


    def tools_node(state: MessagesState) -> MessagesState:
        return tool_node(state, tools_by_name)


    agent_builder = StateGraph(MessagesState)

    agent_builder.add_node("llm_call", llm_node)
    agent_builder.add_node("tool_node", tools_node)
    agent_builder.add_edge(START, "llm_call")
    agent_builder.add_edge("tool_node", "llm_call")
    agent_builder.add_conditional_edges(
        "llm_call",
        should_continue,
        {
            "tool_node": "tool_node",
            "end": END,
        },
    )

    return agent_builder.compile()
