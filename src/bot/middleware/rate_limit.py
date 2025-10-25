"""
Gemini Image Bot - Rate Limiting Middleware
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Middleware for rate limiting user requests.
Developed by Amin Davodian
"""

from datetime import datetime, timedelta
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject
from loguru import logger


class RateLimitMiddleware(BaseMiddleware):
    """
    Middleware to enforce rate limits on user requests.
    
    Tracks daily and hourly request counts per user and
    prevents spam by enforcing configurable limits.
    """

    def __init__(
        self,
        max_requests_per_day: int = 50,
        max_requests_per_hour: int = 10,
    ):
        """
        Initialize rate limiter.
        
        Args:
            max_requests_per_day: Maximum requests per user per day
            max_requests_per_hour: Maximum requests per user per hour
        """
        super().__init__()
        self.max_requests_per_day = max_requests_per_day
        self.max_requests_per_hour = max_requests_per_hour
        
        # In-memory storage for rate tracking
        # Format: {user_id: {"daily": [], "hourly": []}}
        self.request_tracker: Dict[int, Dict[str, list]] = {}
        
        logger.info(
            f"Rate limiter initialized: {max_requests_per_day}/day, "
            f"{max_requests_per_hour}/hour"
        )

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        """
        Process incoming events with rate limiting.
        
        Args:
            handler: Next handler in chain
            event: Telegram event
            data: Handler data
            
        Returns:
            Handler result
        """
        # Only apply rate limiting to messages
        if not isinstance(event, Message):
            return await handler(event, data)

        user_id = event.from_user.id
        current_time = datetime.utcnow()

        # Initialize tracker for new users
        if user_id not in self.request_tracker:
            self.request_tracker[user_id] = {"daily": [], "hourly": []}

        # Clean old timestamps
        self._clean_old_timestamps(user_id, current_time)

        # Check rate limits
        daily_count = len(self.request_tracker[user_id]["daily"])
        hourly_count = len(self.request_tracker[user_id]["hourly"])

        # Check hourly limit
        if hourly_count >= self.max_requests_per_hour:
            logger.warning(
                f"User {user_id} exceeded hourly limit: {hourly_count}/{self.max_requests_per_hour}"
            )
            await event.answer(
                "⚠️ شما به محدودیت ساعتی رسیده‌اید!\n"
                f"حداکثر {self.max_requests_per_hour} درخواست در ساعت مجاز است.\n"
                "لطفاً کمی صبر کنید و دوباره تلاش کنید."
            )
            return

        # Check daily limit
        if daily_count >= self.max_requests_per_day:
            logger.warning(
                f"User {user_id} exceeded daily limit: {daily_count}/{self.max_requests_per_day}"
            )
            await event.answer(
                "⚠️ شما به محدودیت روزانه رسیده‌اید!\n"
                f"حداکثر {self.max_requests_per_day} درخواست در روز مجاز است.\n"
                "لطفاً فردا دوباره تلاش کنید."
            )
            return

        # Record request
        self.request_tracker[user_id]["daily"].append(current_time)
        self.request_tracker[user_id]["hourly"].append(current_time)

        logger.debug(
            f"User {user_id} request tracked: "
            f"daily={daily_count+1}/{self.max_requests_per_day}, "
            f"hourly={hourly_count+1}/{self.max_requests_per_hour}"
        )

        # Continue to next handler
        return await handler(event, data)

    def _clean_old_timestamps(self, user_id: int, current_time: datetime) -> None:
        """
        Remove expired timestamps from tracker.
        
        Args:
            user_id: User ID to clean
            current_time: Current timestamp
        """
        # Remove timestamps older than 24 hours from daily tracker
        day_ago = current_time - timedelta(days=1)
        self.request_tracker[user_id]["daily"] = [
            ts for ts in self.request_tracker[user_id]["daily"]
            if ts > day_ago
        ]

        # Remove timestamps older than 1 hour from hourly tracker
        hour_ago = current_time - timedelta(hours=1)
        self.request_tracker[user_id]["hourly"] = [
            ts for ts in self.request_tracker[user_id]["hourly"]
            if ts > hour_ago
        ]

    def get_user_limits(self, user_id: int) -> Dict[str, int]:
        """
        Get current usage for a user.
        
        Args:
            user_id: User ID
            
        Returns:
            Dictionary with current daily and hourly counts
        """
        if user_id not in self.request_tracker:
            return {"daily": 0, "hourly": 0}

        current_time = datetime.utcnow()
        self._clean_old_timestamps(user_id, current_time)

        return {
            "daily": len(self.request_tracker[user_id]["daily"]),
            "hourly": len(self.request_tracker[user_id]["hourly"]),
            "daily_remaining": self.max_requests_per_day - len(self.request_tracker[user_id]["daily"]),
            "hourly_remaining": self.max_requests_per_hour - len(self.request_tracker[user_id]["hourly"]),
        }

    def reset_user_limits(self, user_id: int) -> None:
        """
        Reset rate limits for a specific user.
        
        Args:
            user_id: User ID to reset
        """
        if user_id in self.request_tracker:
            self.request_tracker[user_id] = {"daily": [], "hourly": []}
            logger.info(f"Rate limits reset for user {user_id}")
