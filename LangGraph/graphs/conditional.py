from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class AgentState(TypedDict):
    num1: int
    num2: int
    op: str
    final: int 



def adder(state:AgentState) -> AgentState:
    '''This node adds 2 numbers'''
    state['final'] = state['num1'] + state['num2']
    return state


def subtractor(state:AgentState) -> AgentState:
    '''This node subtracts 2 numbers'''
    state['final'] = state['num1'] - state['num2']
    return state


def router(state:AgentState) -> AgentState:
    '''This is the junction before - add/subtract'''

    if state['op'] == '+':
        return "addition"
    else:
        return "subtraction"
    


graph = StateGraph(AgentState)
graph.add_node("add", adder)
graph.add_node("subtract", subtractor)
graph.add_node("router", lambda state:state)    # passthrough function - bcos state remains same after comparison


graph.add_edge(START, "router")
graph.add_conditional_edges(
    source = "router",
    path = router,                                                  # returns edges 
    path_map = {"addition": "add", "subtraction":"subtract"}        # {edge:node}
)
graph.add_edge("add", END)
graph.add_edge("subtract", END)



app = graph.compile()


img = app.get_graph().draw_mermaid_png()
with open("logs/conditional_graph.png", "wb") as f:
    f.write(img)


res = app.invoke({"num1":5, "num2":4, "op":'-'})
print(res)
