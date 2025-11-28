from langchain_ollama import ChatOllama
from app.config import settings
from langchain_openai import ChatOpenAI


def get_llm() -> ChatOllama:
    """
    Базовая моделька для работы c ии
    """
    return ChatOpenAI(
        model="gpt-4.1",
        api_key=settings.API_KEY_OPENAI
    )