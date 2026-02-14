from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI
from app.core.config import get_settings

settings = get_settings()

# Initialize Azure OpenAI LLM
llm = AzureChatOpenAI(
    azure_deployment=settings.AZURE_OPENAI_DEPLOYMENT_NAME,
    azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
    api_key=settings.AZURE_OPENAI_API_KEY,
    api_version=settings.AZURE_OPENAI_API_VERSION,
)

# Define Prompt
refinement_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert AI Prompt Engineer. Your goal is to refine the user's initial request into a detailed, structured prompt suitable for generating an AI agent."),
    ("user", "User Request: {user_input}\n\nRefine this prompt to be more specific, including potential constraints, required capabilities, and desired improved outcomes.")
])

# Chain
refinement_chain = refinement_prompt | llm

def refine_prompt(user_input: str) -> str:
    response = refinement_chain.invoke({"user_input": user_input})
    content = response.content
    if isinstance(content, list):
        content = " ".join(str(c) for c in content)
    return str(content)
