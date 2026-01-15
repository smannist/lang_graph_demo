import operator

from langchain.messages import AnyMessage
from typing_extensions import TypedDict, Annotated, List
from dataclasses import dataclass


@dataclass(frozen=True)
class MessagesState(TypedDict):
    messages: Annotated[List[AnyMessage], operator.add]
    llm_calls: int
