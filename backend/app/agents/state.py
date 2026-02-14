from typing import TypedDict, Annotated, List, Dict, Any
import operator
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]
    current_step: str
    user_input: str
    refined_prompt: str
    analysis_results: Dict[str, Any]
    validation_status: str
    generated_agent_code: str
    test_results: Dict[str, Any]
    deployment_status: str
