from typing import TypedDict, List
from langgraph.graph import StateGraph

# State schema

class AgentState(TypedDict):
    values: List[int]
    name: str
    result: str



# Nodes

def process(state:AgentState) -> AgentState:
    '''
    Node that processes the input values and name to produce a result
    '''
    state["result"] = f"Hi there {state['name']}! Your sum is {sum(state['values'])}"
    return state


graph = StateGraph(AgentState)
graph.add_node("processor", process)
graph.set_entry_point("processor")
graph.set_finish_point("processor")

app = graph.compile()


img = app.get_graph().draw_mermaid_png()
with open("logs/multi_input_graph.png", "wb") as f:
    f.write(img)


res = app.invoke({"values":[1,2,3,4,5], "name":"Soham"})
print(res)
# {'values': [1, 2, 3, 4, 5], 'name': 'Soham', 'result': 'Hi there Soham! Your sum is 15'}