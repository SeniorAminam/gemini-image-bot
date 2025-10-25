"""
Gemini Image Bot - Configuration
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Configuration management using Pydantic Settings.
Developed by Amin Davodian
"""

from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    All settings can be configured via .env file or environment variables.
    """
    
    # Telegram Bot Configuration
    bot_token: str = Field(..., description="Telegram Bot API Token")
    admin_ids: str = Field(default="", description="Comma-separated admin user IDs")
    
    # Google Gemini API Configuration
    gemini_api_key: str = Field(..., description="Google Gemini API Key")
    
    # Database Configuration
    database_url: str = Field(
        default="sqlite+aiosqlite:///./gemini_bot.db",
        description="Database connection URL"
    )
    
    # Rate Limiting Configuration
    max_requests_per_day: int = Field(default=50, description="Max requests per user per day")
    max_requests_per_hour: int = Field(default=10, description="Max requests per user per hour")
    
    # Image Generation Configuration
    default_aspect_ratio: str = Field(default="1:1", description="Default aspect ratio for images")
    max_image_size_mb: int = Field(default=10, description="Maximum image size in MB")
    
    # Logging Configuration
    log_level: str = Field(default="INFO", description="Logging level")
    log_file: str = Field(default="logs/bot.log", description="Log file path")
    
    # Features Configuration
    enable_history: bool = Field(default=True, description="Enable generation history")
    enable_stats: bool = Field(default=True, description="Enable statistics tracking")
    enable_watermark: bool = Field(default=True, description="Enable SynthID watermark")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    @property
    def admin_list(self) -> List[int]:
        """
        Parse admin IDs from comma-separated string.
        
        Returns:
            List of admin user IDs
        """
        if not self.admin_ids:
            return []
        return [int(id_.strip()) for id_ in self.admin_ids.split(",") if id_.strip()]
    
    def is_admin(self, user_id: int) -> bool:
        """
        Check if user is an admin.
        
        Args:
            user_id: Telegram user ID
            
        Returns:
            True if user is admin, False otherwise
        """
        return user_id in self.admin_list


# Global settings instance
settings = Settings()
