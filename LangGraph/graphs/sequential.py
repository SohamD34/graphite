from typing import TypedDict, List
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name: str
    age: int
    final: str



def first_node(state: AgentState) -> AgentState:
    '''
    First node of sequence
    '''
    state["final"] = f"Hi {state['name']}."
    return state


def second_node(state: AgentState) -> AgentState:
    '''
    Second node of sequence
    '''
    state["final"] = state["final"] + f" Your age is {state['age']} years."
    return state


graph = StateGraph(AgentState)
graph.add_node("first", first_node)
graph.add_node("second", second_node)
graph.add_edge("first", "second")

graph.set_entry_point("first")
graph.set_finish_point("second")

app = graph.compile()


img = app.get_graph().draw_mermaid_png()
with open("logs/sequential_graph.png", "wb") as f:
    f.write(img)


res = app.invoke({"name":"Soham", "age":22})
print(res)

