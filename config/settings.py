import os
from typing import Optional
try:
    from pydantic_settings import BaseSettings
except ImportError:
    from pydantic import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings"""
    
    # API Configuration
    API_BASE_URL: str = Field(
        default="http://localhost:8000",
        description="Base URL for the Echo MCP FastAPI backend"
    )
    
    # App Configuration
    APP_NAME: str = "Echo MCP Dashboard"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Session Configuration
    SESSION_TIMEOUT: int = Field(default=1800, description="Session timeout in seconds")
    
    # WebSocket Configuration
    WS_BASE_URL: str = Field(
        default="ws://localhost:8000",
        description="WebSocket base URL"
    )
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()
