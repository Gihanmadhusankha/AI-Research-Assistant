from typing import Annotated, List
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    """
    Represents the state of an agent, including its messages and other relevant information.
    """
    messages:Annotated[List[BaseMessage], add_messages]
    remaining_steps: int
    # Add other relevant fields for the agent's state here