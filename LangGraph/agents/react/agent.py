from typing import Annotated, Sequence, TypedDict
from langchain_core.messages import BaseMessage, ToolMessage, SystemMessage
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode


# Reducer Function - 
#       Rule to control how the updates from the nodes are combined with the exisitng state.
#       Tells us how to merge new data into the current state


class AgentState(TypedDict):
    '''
    Annotated - add datatype context in metadata
        - Seq[BaseMessage] - datatype
        - add_messages - the function to add metadata
    '''
    messages: Annotated[Sequence[BaseMessage], add_messages]


# Defining our tool

@tool
def add(a: int, b: int):
    '''Adds two numbers together'''
    return a+b


# Binding the tools with LLM 

tools = [add]
model = ChatOllama(model='llama3.2:latest', base_url='http://localhost:11434').bind_tools(tools)


# LLM instance

def model_call(state:AgentState) -> AgentState:
    system_prompt = SystemMessage(
        content="You are an AI assistant. Please answer my query to the best of your ability."
    )
    response = model.invoke([system_prompt] + state["messages"])
    return {"messages":[response]}



def should_continue(state:AgentState):
    messages = state["messages"]
    last_message = messages[-1]

    if not last_message.tool_calls:
        return "end"
    else:
        return "continue"
    

# Graph

graph = StateGraph(AgentState)
graph.add_node("agent", model_call)

tool_node = ToolNode(tools=tools)
graph.add_node("tools", tool_node)

graph.set_entry_point("agent")

graph.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "tools",
        "end": END,
    },
)

graph.add_edge("tools", "agent")


app = graph.compile()

img = app.get_graph().draw_mermaid_png()
with open("logs/tool_graph.png", "wb") as f:
    f.write(img)



# Print utils

def print_stream(stream):
    for s in stream:
        msg = s["messages"][-1]
        if isinstance(msg, tuple):
            print(msg)
        else:
            msg.pretty_print()



# Call

inputs = {"messages":[("user", "Add 3+4.")]}
res = app.stream(inputs, stream_mode="values")
print_stream(res)

with open("logs/logging.txt", "w") as f:
    for s in res:
        f.write(str(s) + "\n")