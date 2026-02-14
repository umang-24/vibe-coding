from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from app.agents.orchestrator import app_graph
from app.agents.state import AgentState

router = APIRouter()

class AgentRequest(BaseModel):
    user_input: str

@router.post("/create", response_model=dict)
async def create_agent(request: AgentRequest):
    """
    Initiates the agent creation workflow.
    """
    initial_state: AgentState = {
        "messages": [],
        "current_step": "start",
        "user_input": request.user_input,
        "refined_prompt": "",
        "analysis_results": {},
        "validation_status": "pending",
        "generated_agent_code": "",
        "test_results": {},
        "deployment_status": "pending"
    }
    
    # Run the graph (synchronously for PoC simplicity, can be async)
    result = app_graph.invoke(initial_state) # type: ignore
    
    return {
        "status": "completed",
        "final_state": result
    }

@router.get("/health")
async def health_check():
    return {"status": "ok"}
