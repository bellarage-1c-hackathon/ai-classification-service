from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    TOKEN: str
    OLLAMA_URL: str
    OLLAMA_MODEL: str
    API_KEY_OPENAI: str

    class Config:
        env_file = ".env"
        extra = "allow"

settings = Settings()