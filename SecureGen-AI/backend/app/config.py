from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "SecureGen AI"
    database_url: str = "sqlite:///./securegen.db"
    llm_provider: str = "mock"
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    langsmith_tracing: bool = False
    langsmith_api_key: str = ""
    langsmith_project: str = "SecureGen-AI"
    max_input_chars: int = 12000
    max_upload_mb: int = 5
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
