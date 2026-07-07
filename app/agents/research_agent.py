import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.graph import StateGraph
from langgraph.prebuilt import create_react_agent
from app.schemas.state import AgentState
from typing import Literal
load_dotenv()

llm = ChatGroq(groq_api_key=os.getenv("GROQ_API_KEY"), model_name="qwen/qwen3-32b")
search_tool = TavilySearchResults(max_results=3, tavily_api_key=os.getenv("TAVILY_API_KEY"))

#Nodes
def call_model(state:AgentState):
    response=llm.invoke(state["messages"])
    return {"messages":response,"remaining_steps":state["remaining_steps"]-1}

def call_tools(state:AgentState):
    query = state["messages"][-1].content
    search_result = search_tool.invoke(query)
    return {"messages": [("system", f"Search results: {search_result}")]}

def router(state: AgentState) -> Literal["tools", "__end__"]:
    last_msg = state["messages"][-1].content.lower()
    
    keywords = ["latest", "news", "current", "2026", "who is"]
    if any(word in last_msg for word in keywords):
        return "tools"
    return "__end__"

workflow=StateGraph(AgentState)
workflow.add_node("agent", call_model)
workflow.add_node("tools", call_tools)

workflow.set_entry_point("agent")
workflow.add_conditional_edges("agent", router)
workflow.add_edge("tools", "agent")

research_agent = workflow.compile()