from langgraph.graph import StateGraph, END
from app.agents.state import AgentState
from app.agents.refinement import refine_prompt
from app.agents.analysis import analyze_request
from app.agents.generation import generate_agent
from app.governance.guardrails_engine import validate_agent_code
from app.testing.framework import run_agent_tests

# Define node functions
def prompt_refinement_node(state: AgentState):
    refined = refine_prompt(state["user_input"])
    return {"current_step": "refinement", "refined_prompt": refined}

def analysis_node(state: AgentState):
    analysis = analyze_request(state["refined_prompt"])
    return {"current_step": "analysis", "analysis_results": analysis}

def agent_generation_node(state: AgentState):
    code = generate_agent(state["analysis_results"])
    return {"current_step": "generation", "generated_agent_code": code}

def validation_node(state: AgentState):
    validation = validate_agent_code(state["generated_agent_code"])
    status = "passed" if validation["is_safe"] else "failed"
    return {"current_step": "validation", "validation_status": status}

def testing_node(state: AgentState):
    if state["validation_status"] == "failed":
        return {"current_step": "testing", "test_results": {"passed": False, "reason": "Validation failed"}}
    
    results = run_agent_tests(state["generated_agent_code"])
    return {"current_step": "testing", "test_results": results}

def deployment_node(state: AgentState):
    if state["test_results"].get("passed", False):
        return {"current_step": "deployment", "deployment_status": "deployed"}
    return {"current_step": "deployment", "deployment_status": "failed"}

# Build the graph
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("refinement", prompt_refinement_node)
workflow.add_node("analysis", analysis_node)
workflow.add_node("generation", agent_generation_node)
workflow.add_node("validation", validation_node)
workflow.add_node("testing", testing_node)
workflow.add_node("deployment", deployment_node)

# Set entry point
workflow.set_entry_point("refinement")

# Add edges (linear flow for now, can be conditional)
workflow.add_edge("refinement", "analysis")
workflow.add_edge("analysis", "generation")
workflow.add_edge("generation", "validation")
workflow.add_edge("validation", "testing")
workflow.add_edge("testing", "deployment")
workflow.add_edge("deployment", END)

# Compile graph
app_graph = workflow.compile()
