from typing import Annotated, List, TypedDict

from langchain_core.messages import AnyMessage, HumanMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from llm_client import chat


class AgentState(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]


def chat_node(state: AgentState) -> AgentState:
    """chat with llm"""
    state["messages"] = chat(messages=state["messages"])
    return state


def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("chat_node", chat_node)
    graph.add_edge(START, "chat_node")
    graph.add_edge("chat_node", END)
    app = graph.compile()
    return app


app = build_graph()

results = app.invoke({"messages": [HumanMessage(content="how are you?")]})
print(results["messages"][-1])
