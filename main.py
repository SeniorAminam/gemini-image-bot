"""
Gemini Image Bot - Main Entry Point
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Main bot application file.
Developed by Amin Davodian
"""

import asyncio
import sys
from pathlib import Path

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from loguru import logger

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.bot.handlers import admin, history, image_generation, start
from src.bot.middleware import RateLimitMiddleware
from src.database import DatabaseManager
from src.services import GeminiService
from src.utils import settings, setup_logger


async def main():
    """Main bot application."""
    
    # Setup logging
    setup_logger(
        log_level=settings.log_level,
        log_file=settings.log_file
    )
    
    logger.info("=" * 60)
    logger.info("Gemini Image Bot Starting...")
    logger.info("Developed by Amin Davodian (Mohammadamin Davodian)")
    logger.info("=" * 60)
    
    # Initialize bot
    bot = Bot(
        token=settings.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Initialize dispatcher
    dp = Dispatcher()
    
    # Initialize database
    db = DatabaseManager(settings.database_url)
    await db.init_db()
    logger.info("Database initialized")
    
    # Initialize Gemini service
    gemini = GeminiService(api_key=settings.gemini_api_key)
    logger.info("Gemini service initialized")
    
    # Setup middleware
    rate_limiter = RateLimitMiddleware(
        max_requests_per_day=settings.max_requests_per_day,
        max_requests_per_hour=settings.max_requests_per_hour
    )
    dp.message.middleware(rate_limiter)
    logger.info("Middleware configured")
    
    # Register handlers
    dp.include_router(start.router)
    dp.include_router(image_generation.router)
    dp.include_router(history.router)
    dp.include_router(admin.router)
    logger.info("Handlers registered")
    
    # Inject dependencies
    @dp.update.outer_middleware()
    async def inject_dependencies(handler, event, data):
        """Inject database and gemini service into handlers."""
        data["db"] = db
        data["gemini"] = gemini
        data["rate_limiter"] = rate_limiter
        return await handler(event, data)
    
    # Bot info
    bot_info = await bot.get_me()
    logger.info(f"Bot @{bot_info.username} initialized")
    logger.success(f"Admins: {settings.admin_list}")
    
    # Start polling
    try:
        logger.success("Bot started polling...")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except KeyboardInterrupt:
        logger.warning("Bot stopped by user")
    except Exception as e:
        logger.error(f"Bot error: {str(e)}")
        raise
    finally:
        await bot.session.close()
        logger.info("Bot session closed")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped")
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        sys.exit(1)
