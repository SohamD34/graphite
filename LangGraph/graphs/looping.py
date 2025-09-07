from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
import random


class AgentState(TypedDict):
    name: str 
    numbers: List[int]
    counter: int


def greeting(state: AgentState) -> AgentState:
    '''Greeting node for the user'''
    state['name'] = f"Hi there {state['name']}"
    state['counter'] = 0
    return state


def randomise(state:AgentState) -> AgentState:
    '''Generates a random number between 0 and 10'''
    state['numbers'].append(random.randint(0, 10))
    state['counter'] += 1
    return state


def decide_continue(state:AgentState) -> AgentState:
    '''Function to decide what to do next'''
    if state['counter'] < 5:
        return "loop"
    else:
        return "exit"
    



graph = StateGraph(AgentState)

graph.add_node("greeting", greeting)
graph.add_node("random", randomise)

graph.add_edge(START, "greeting")
graph.add_edge("greeting", "random")

graph.add_conditional_edges(
    "random",
    decide_continue,
    {"loop": "random", "exit":END}
)


app = graph.compile()


img = app.get_graph().draw_mermaid_png()
with open("logs/looping_graph.png", "wb") as f:
    f.write(img)
 

res = app.invoke({"name":"Soham", "numbers":[]})
print(res)