from fastapi import FastAPI
from app.core.config import settings
from app.llm.llmservice import LLMAssistant

llm_assistant = LLMAssistant(model_name=settings.MODEL_NAME, api_key=settings.LLM_API_KEY)

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION, description="An AI-powered knowledge assistant for various tasks.")

@app.get("/")
def home():
    return {
    "application": settings.APP_NAME,
    "version": settings.APP_VERSION,
    "status": "Running"
}

@app.get("/health")
def health_check():
    return {"status": "UP"}

@app.get("/query/{query}")
def query(query: str):
    return {
        "query": query,
        "response": llm_assistant.generate_response(query)
    }