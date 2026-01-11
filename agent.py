
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, ToolMessage
from tools import control_atomberg_device

class AgentState(TypedDict):
    messages: List[BaseMessage]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0).bind_tools([control_atomberg_device])

def planner(state: AgentState):
    r = llm.invoke(state["messages"])
    return {"messages": state["messages"] + [r]}

def router(state: AgentState):
    last = state["messages"][-1]
    if getattr(last, "tool_calls", None):
        return "tool_executor"
    return END

def tool_executor(state: AgentState):
    last = state["messages"][-1]
    tc = last.tool_calls[0]
    result = control_atomberg_device.invoke(tc["args"])
    return {"messages": state["messages"] + [ToolMessage(content=str(result), tool_call_id=tc["id"])]}

builder = StateGraph(AgentState)
builder.add_node("planner", planner)
builder.add_node("tool_executor", tool_executor)
builder.set_entry_point("planner")
builder.add_conditional_edges("planner", router, {"tool_executor": "tool_executor", END: END})
builder.add_edge("tool_executor", END)
graph = builder.compile()
