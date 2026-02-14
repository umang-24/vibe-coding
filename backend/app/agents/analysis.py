from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI
from app.core.config import get_settings
from typing import Dict, Any
import json

settings = get_settings()

llm = AzureChatOpenAI(
    azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT_NAME,
    azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
    api_key=settings.AZURE_OPENAI_API_KEY,
    api_version=settings.AZURE_OPENAI_API_VERSION,
)

analysis_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an AI Systems Analyst. Analyze the refined prompt to identify technical requirements, potential challenges, and missing information."),
    ("user", "Refined Prompt: {refined_prompt}\n\nProvide a JSON analysis with keys: 'feasibility', 'implied_tools', 'potential_risks', 'clarification_questions'.")
])

analysis_chain = analysis_prompt | llm

def analyze_request(refined_prompt: str) -> Dict[str, Any]:
    response = analysis_chain.invoke({"refined_prompt": refined_prompt})
    try:
        # Basic cleanup to ensure JSON parsing if LLM wraps in backticks
        content = response.content
        if isinstance(content, list):
            content = " ".join(str(c) for c in content)
        else:
            content = str(content)
            
        content = content.strip()
        if content.startswith("```json"):
            content = content[7:-3]
        return json.loads(content)
    except json.JSONDecodeError:
        return {"error": "Failed to parse analysis", "raw_content": response.content}
