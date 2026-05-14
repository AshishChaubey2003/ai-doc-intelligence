from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Enterprise AI Doc Intelligence"
    APP_ENV: str = "development"
    DEBUG: bool = True
    SECRET_KEY: str = "change-this-in-production-min-32-chars!!"

    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres123@localhost:5432/doc_intelligence"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"

    # AI Keys
    OPENAI_API_KEY: str = ""
    GROQ_API_KEY: str = ""

    # Pinecone
    PINECONE_API_KEY: str = ""
    PINECONE_ENV: str = "us-east-1-aws"
    PINECONE_INDEX: str = "doc-intelligence"

    # n8n
    N8N_URL: str = "http://n8n:5678"
    N8N_USERNAME: str = "admin"
    N8N_PASSWORD: str = "admin123"
    N8N_WEBHOOK_SECRET: str = "webhook-secret"

    # Files
    MAX_FILE_SIZE_MB: int = 50
    ALLOWED_EXTENSIONS: str = "pdf,docx,txt,png,jpg,jpeg"
    UPLOAD_DIR: str = "/app/uploads"

    # JWT
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60

    # CORS
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8000"

    @property
    def allowed_extensions_list(self) -> List[str]:
        return self.ALLOWED_EXTENSIONS.split(",")

    @property
    def allowed_origins_list(self) -> List[str]:
        return self.ALLOWED_ORIGINS.split(",")

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()