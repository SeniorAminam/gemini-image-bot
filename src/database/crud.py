"""
Gemini Image Bot - Database CRUD Operations
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

CRUD operations for database management.
Developed by Amin Davodian
"""

from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any

from sqlalchemy import desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import selectinload, sessionmaker

from .models import AdminLog, Base, GenerationHistory, User, UserStats


class DatabaseManager:
    """
    Database manager class for handling all database operations.
    
    This class provides methods for user management, generation history,
    statistics, and admin logging.
    """

    def __init__(self, database_url: str):
        """
        Initialize database manager.
        
        Args:
            database_url: SQLAlchemy database URL
        """
        self.engine = create_async_engine(database_url, echo=False)
        self.async_session = sessionmaker(
            self.engine, class_=AsyncSession, expire_on_commit=False
        )

    async def init_db(self) -> None:
        """Initialize database tables."""
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

    async def get_session(self) -> AsyncSession:
        """Get async database session."""
        async with self.async_session() as session:
            return session

    # ==================== User Operations ====================

    async def get_or_create_user(
        self,
        user_id: int,
        username: Optional[str] = None,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
    ) -> User:
        """
        Get existing user or create new one.
        
        Args:
            user_id: Telegram user ID
            username: Telegram username
            first_name: User's first name
            last_name: User's last name
            
        Returns:
            User object
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(User.user_id == user_id)
            )
            user = result.scalar_one_or_none()

            if user:
                # Update user info and last active
                user.username = username
                user.first_name = first_name
                user.last_name = last_name
                user.last_active = datetime.utcnow()
            else:
                # Create new user
                user = User(
                    user_id=user_id,
                    username=username,
                    first_name=first_name,
                    last_name=last_name,
                )
                session.add(user)
                
                # Create user stats
                stats = UserStats(user_id=user_id)
                session.add(stats)

            await session.commit()
            await session.refresh(user)
            return user

    async def get_user(self, user_id: int) -> Optional[User]:
        """
        Get user by ID.
        
        Args:
            user_id: Telegram user ID
            
        Returns:
            User object or None
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(User.user_id == user_id)
            )
            return result.scalar_one_or_none()

    async def update_user(self, user_id: int, **kwargs) -> Optional[User]:
        """
        Update user information.
        
        Args:
            user_id: Telegram user ID
            **kwargs: Fields to update
            
        Returns:
            Updated User object or None
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(User.user_id == user_id)
            )
            user = result.scalar_one_or_none()

            if user:
                for key, value in kwargs.items():
                    if hasattr(user, key):
                        setattr(user, key, value)
                await session.commit()
                await session.refresh(user)

            return user

    async def reset_daily_limit(self, user_id: int) -> None:
        """
        Reset user's daily generation counter.
        
        Args:
            user_id: Telegram user ID
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(User.user_id == user_id)
            )
            user = result.scalar_one_or_none()

            if user:
                today = datetime.utcnow().date()
                last_reset = user.last_reset_date.date() if user.last_reset_date else None

                if last_reset != today:
                    user.daily_generations = 0
                    user.last_reset_date = datetime.utcnow()
                    await session.commit()

    async def increment_generation_count(self, user_id: int) -> None:
        """
        Increment user's generation counters.
        
        Args:
            user_id: Telegram user ID
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(User.user_id == user_id)
            )
            user = result.scalar_one_or_none()

            if user:
                user.total_generations += 1
                user.daily_generations += 1
                await session.commit()

    # ==================== Generation History Operations ====================

    async def add_generation(
        self,
        user_id: int,
        prompt: str,
        success: bool = True,
        error_message: Optional[str] = None,
        **kwargs
    ) -> GenerationHistory:
        """
        Add generation record to history.
        
        Args:
            user_id: Telegram user ID
            prompt: Generation prompt
            success: Whether generation succeeded
            error_message: Error message if failed
            **kwargs: Additional generation details
            
        Returns:
            GenerationHistory object
        """
        async with self.async_session() as session:
            generation = GenerationHistory(
                user_id=user_id,
                prompt=prompt,
                success=success,
                error_message=error_message,
                **kwargs
            )
            session.add(generation)
            await session.commit()
            await session.refresh(generation)
            return generation

    async def get_user_history(
        self, user_id: int, limit: int = 10, offset: int = 0
    ) -> List[GenerationHistory]:
        """
        Get user's generation history.
        
        Args:
            user_id: Telegram user ID
            limit: Maximum number of records
            offset: Records to skip
            
        Returns:
            List of GenerationHistory objects
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(GenerationHistory)
                .where(GenerationHistory.user_id == user_id)
                .order_by(desc(GenerationHistory.created_at))
                .limit(limit)
                .offset(offset)
            )
            return result.scalars().all()

    async def get_recent_generations(
        self, limit: int = 50
    ) -> List[GenerationHistory]:
        """
        Get recent generations across all users.
        
        Args:
            limit: Maximum number of records
            
        Returns:
            List of GenerationHistory objects
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(GenerationHistory)
                .order_by(desc(GenerationHistory.created_at))
                .limit(limit)
            )
            return result.scalars().all()

    # ==================== Statistics Operations ====================

    async def update_user_stats(
        self, user_id: int, success: bool, tokens_used: int, generation_time: float
    ) -> None:
        """
        Update user statistics.
        
        Args:
            user_id: Telegram user ID
            success: Whether generation succeeded
            tokens_used: Number of tokens consumed
            generation_time: Time taken for generation
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(UserStats).where(UserStats.user_id == user_id)
            )
            stats = result.scalar_one_or_none()

            if stats:
                stats.total_prompts += 1
                if success:
                    stats.successful_generations += 1
                else:
                    stats.failed_generations += 1
                stats.total_tokens_used += tokens_used
                
                # Update average generation time
                total_gens = stats.successful_generations + stats.failed_generations
                stats.avg_generation_time = (
                    (stats.avg_generation_time * (total_gens - 1) + generation_time)
                    / total_gens
                )
                
                stats.last_updated = datetime.utcnow()
                await session.commit()

    async def get_user_stats(self, user_id: int) -> Optional[UserStats]:
        """
        Get user statistics.
        
        Args:
            user_id: Telegram user ID
            
        Returns:
            UserStats object or None
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(UserStats).where(UserStats.user_id == user_id)
            )
            return result.scalar_one_or_none()

    async def get_global_stats(self) -> Dict[str, Any]:
        """
        Get global bot statistics.
        
        Returns:
            Dictionary with global stats
        """
        async with self.async_session() as session:
            # Total users
            total_users = await session.execute(select(func.count(User.user_id)))
            
            # Total generations
            total_generations = await session.execute(
                select(func.count(GenerationHistory.id))
            )
            
            # Successful generations
            successful_gens = await session.execute(
                select(func.count(GenerationHistory.id)).where(
                    GenerationHistory.success == True
                )
            )
            
            # Total tokens used
            total_tokens = await session.execute(
                select(func.sum(UserStats.total_tokens_used))
            )

            return {
                "total_users": total_users.scalar() or 0,
                "total_generations": total_generations.scalar() or 0,
                "successful_generations": successful_gens.scalar() or 0,
                "total_tokens_used": total_tokens.scalar() or 0,
            }

    # ==================== Admin Operations ====================

    async def add_admin_log(
        self,
        admin_id: int,
        action: str,
        target_user_id: Optional[int] = None,
        details: Optional[str] = None,
    ) -> AdminLog:
        """
        Add admin action log.
        
        Args:
            admin_id: Admin user ID
            action: Action performed
            target_user_id: Target user ID (if applicable)
            details: Additional details
            
        Returns:
            AdminLog object
        """
        async with self.async_session() as session:
            log = AdminLog(
                admin_id=admin_id,
                action=action,
                target_user_id=target_user_id,
                details=details,
            )
            session.add(log)
            await session.commit()
            await session.refresh(log)
            return log

    async def get_admin_logs(
        self, limit: int = 50, admin_id: Optional[int] = None
    ) -> List[AdminLog]:
        """
        Get admin logs.
        
        Args:
            limit: Maximum number of records
            admin_id: Filter by admin ID
            
        Returns:
            List of AdminLog objects
        """
        async with self.async_session() as session:
            query = select(AdminLog).order_by(desc(AdminLog.created_at)).limit(limit)
            
            if admin_id:
                query = query.where(AdminLog.admin_id == admin_id)
            
            result = await session.execute(query)
            return result.scalars().all()

    async def get_all_users(self, limit: int = 100, offset: int = 0) -> List[User]:
        """
        Get all users with pagination.
        
        Args:
            limit: Maximum number of users
            offset: Records to skip
            
        Returns:
            List of User objects
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User)
                .order_by(desc(User.joined_at))
                .limit(limit)
                .offset(offset)
            )
            return result.scalars().all()

    async def search_users(self, query: str) -> List[User]:
        """
        Search users by username or name.
        
        Args:
            query: Search query
            
        Returns:
            List of matching User objects
        """
        async with self.async_session() as session:
            result = await session.execute(
                select(User).where(
                    (User.username.ilike(f"%{query}%")) |
                    (User.first_name.ilike(f"%{query}%")) |
                    (User.last_name.ilike(f"%{query}%"))
                )
            )
            return result.scalars().all()
