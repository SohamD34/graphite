import os
from typing import TypedDict
from langgraph.graph import StateGraph
from PIL import Image

# We will try to add the user input (message) into a greeting message output
# We define a node (a function) that does so.



# Agent state schema

class AgentState(TypedDict):
    message : str
    response: str



# Node

def greeting_node(state:AgentState) -> AgentState:
    '''
    Node that adds a greeting message to the state
    '''
    state['message'] = "Hey " + state['message'] + "! How is your day going ?"
    return state



# Graph

graph = StateGraph(state_schema=AgentState)

graph.add_node("greeting", greeting_node)           # ("node", runnable)

graph.set_entry_point("greeting")                   # which node to go after start
graph.set_finish_point("greeting")                  # go to end after which node 



# Compilation

app = graph.compile()


# Visualise graph

img = app.get_graph().draw_mermaid_png()
with open("logs/hellograph.png", "wb") as f:
    f.write(img)


# Run

res = app.invoke({"message": "Soham"})
print(res["message"])
# Hey Soham! How is your day going ?