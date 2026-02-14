from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI
from app.core.config import get_settings

settings = get_settings()

llm = AzureChatOpenAI(
    azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT_NAME,
    azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
    api_key=settings.AZURE_OPENAI_API_KEY,
    api_version=settings.AZURE_OPENAI_API_VERSION,
)

generation_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an Expert AI Engineer. Your task is to generate Python code for a LangGraph agent based on the provided specifications."),
    ("user", "Specifications: {analysis_results}\n\nGenerate the complete Python code for a LangGraph agent that meets these requirements. Include necessary imports and comments.")
])

generation_chain = generation_prompt | llm

def generate_agent(analysis_results: dict) -> str:
    # Convert dict to string for prompt
    specs = str(analysis_results)
    response = generation_chain.invoke({"analysis_results": specs})
    
    content = response.content
    if isinstance(content, list):
        content = " ".join(str(c) for c in content)
    else:
        content = str(content)
        
    content = content.strip()
    if content.startswith("```python"):
        content = content[9:-3]
    elif content.startswith("```"):
        content = content[3:-3]
        
    return content
