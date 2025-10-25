"""
Gemini Image Bot - Database Models
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Database models for users, generation history, stats, and admin logs.
Developed by Amin Davodian
"""

from datetime import datetime
from typing import Optional

from sqlalchemy import (
    BigInteger,
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()


class User(Base):
    """
    User model for storing Telegram user information.
    
    Attributes:
        user_id: Telegram user ID (primary key)
        username: Telegram username
        first_name: User's first name
        last_name: User's last name
        is_admin: Admin status flag
        is_banned: Ban status flag
        joined_at: Registration timestamp
        last_active: Last activity timestamp
        total_generations: Total images generated
        daily_generations: Images generated today
        last_reset_date: Date of last daily counter reset
    """
    __tablename__ = "users"

    user_id = Column(BigInteger, primary_key=True, index=True)
    username = Column(String(255), nullable=True)
    first_name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    is_admin = Column(Boolean, default=False)
    is_banned = Column(Boolean, default=False)
    joined_at = Column(DateTime, default=datetime.utcnow)
    last_active = Column(DateTime, default=datetime.utcnow)
    total_generations = Column(Integer, default=0)
    daily_generations = Column(Integer, default=0)
    last_reset_date = Column(DateTime, default=datetime.utcnow)

    # Relationships
    generations = relationship("GenerationHistory", back_populates="user", cascade="all, delete-orphan")
    stats = relationship("UserStats", back_populates="user", cascade="all, delete-orphan", uselist=False)

    def __repr__(self) -> str:
        return f"<User(user_id={self.user_id}, username={self.username})>"


class GenerationHistory(Base):
    """
    Generation history model for tracking image generations.
    
    Attributes:
        id: Primary key
        user_id: Foreign key to User
        prompt: Text prompt used for generation
        input_images_count: Number of input images (for editing)
        aspect_ratio: Generated image aspect ratio
        generation_mode: Type of generation (text-to-image, edit, etc.)
        success: Whether generation was successful
        error_message: Error message if failed
        file_id: Telegram file ID of generated image
        file_size: Size of generated image in bytes
        tokens_used: Tokens consumed for generation
        created_at: Generation timestamp
    """
    __tablename__ = "generation_history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.user_id"), nullable=False, index=True)
    prompt = Column(Text, nullable=False)
    input_images_count = Column(Integer, default=0)
    aspect_ratio = Column(String(10), default="1:1")
    generation_mode = Column(String(50), default="text-to-image")
    success = Column(Boolean, default=True)
    error_message = Column(Text, nullable=True)
    file_id = Column(String(255), nullable=True)
    file_size = Column(Integer, nullable=True)
    tokens_used = Column(Integer, default=1290)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    user = relationship("User", back_populates="generations")

    def __repr__(self) -> str:
        return f"<GenerationHistory(id={self.id}, user_id={self.user_id}, success={self.success})>"


class UserStats(Base):
    """
    User statistics model for tracking detailed usage metrics.
    
    Attributes:
        id: Primary key
        user_id: Foreign key to User (unique)
        total_prompts: Total prompts submitted
        successful_generations: Number of successful generations
        failed_generations: Number of failed generations
        total_tokens_used: Total tokens consumed
        avg_generation_time: Average generation time in seconds
        favorite_aspect_ratio: Most used aspect ratio
        last_updated: Last update timestamp
    """
    __tablename__ = "user_stats"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.user_id"), unique=True, nullable=False, index=True)
    total_prompts = Column(Integer, default=0)
    successful_generations = Column(Integer, default=0)
    failed_generations = Column(Integer, default=0)
    total_tokens_used = Column(Integer, default=0)
    avg_generation_time = Column(Float, default=0.0)
    favorite_aspect_ratio = Column(String(10), default="1:1")
    last_updated = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="stats")

    def __repr__(self) -> str:
        return f"<UserStats(user_id={self.user_id}, total_prompts={self.total_prompts})>"


class AdminLog(Base):
    """
    Admin log model for tracking administrative actions.
    
    Attributes:
        id: Primary key
        admin_id: Telegram user ID of admin
        action: Type of action performed
        target_user_id: Target user ID (if applicable)
        details: Additional action details
        created_at: Action timestamp
    """
    __tablename__ = "admin_logs"

    id = Column(Integer, primary_key=True, autoincrement=True)
    admin_id = Column(BigInteger, nullable=False, index=True)
    action = Column(String(100), nullable=False)
    target_user_id = Column(BigInteger, nullable=True, index=True)
    details = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    def __repr__(self) -> str:
        return f"<AdminLog(id={self.id}, admin_id={self.admin_id}, action={self.action})>"
