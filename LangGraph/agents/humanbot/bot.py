import os
from typing import TypedDict, List
from langchain_core.messages import HumanMessage, BaseMessage
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOllama

load_dotenv()


class AgentState(TypedDict):
    messages: List[BaseMessage]


# Use the correct model name from your ollama list
llm = ChatOllama(model="llama3.1:8b", base_url="http://localhost:11434")


def process(state: AgentState) -> AgentState:
    res = llm.invoke(state['messages'])
    print(f"AI: {res.content}")
    
    # Return updated state with the AI response added to messages
    return {
        "messages": state['messages'] + [res]
    }


graph = StateGraph(AgentState)

graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)

agent = graph.compile()

user_input = input("\nEnter your query : ")

while user_input != "exit":
    agent.invoke({"messages":[HumanMessage(content=user_input)]})
    user_input = input("\nEnter your query : ")