"""
Gemini Image Bot - Start Handler
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Handler for /start command and basic user interactions.
Developed by Amin Davodian
"""

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery
from loguru import logger

from ...database import DatabaseManager
from ...utils import settings
from ..keyboards.user import UserKeyboards

router = Router()


@router.message(Command("start"))
async def cmd_start(message: Message, db: DatabaseManager):
    """
    Handle /start command.
    
    Args:
        message: Telegram message
        db: Database manager instance
    """
    user = message.from_user
    
    # Register or update user in database
    await db.get_or_create_user(
        user_id=user.id,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name,
    )
    
    logger.info(f"User {user.id} (@{user.username}) started the bot")
    
    welcome_text = (
        f"👋 سلام {user.first_name} عزیز!\n\n"
        "به ربات تولید تصویر Gemini خوش آمدید! 🎨\n\n"
        "با این ربات می‌توانید:\n"
        "▪️ با توضیح متنی، تصاویر خلاقانه بسازید\n"
        "▪️ تصاویر خود را ویرایش کنید\n"
        "▪️ چندین تصویر را با هم ترکیب کنید\n"
        "▪️ از نسبت‌های مختلف تصویر استفاده کنید\n\n"
        "🤖 قدرت گرفته از Gemini 2.5 Flash Image\n"
        f"💎 محدودیت روزانه: {settings.max_requests_per_day} تصویر\n\n"
        "برای شروع، یک گزینه را از منو انتخاب کنید 👇"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=UserKeyboards.main_menu()
    )


@router.message(Command("help"))
async def cmd_help(message: Message):
    """
    Handle /help command.
    
    Args:
        message: Telegram message
    """
    help_text = (
        "📚 راهنمای استفاده از ربات\n\n"
        "🎨 *ساخت تصویر (Text-to-Image)*\n"
        "یک توضیح دقیق از تصویر مورد نظرتان بنویسید و ربات آن را برایتان می‌سازد.\n\n"
        "📝 *ویرایش تصویر*\n"
        "یک تصویر ارسال کنید و توضیح دهید چه تغییری می‌خواهید. "
        "می‌توانید المان اضافه/حذف کنید یا استایل تصویر را تغییر دهید.\n\n"
        "🎭 *ترکیب تصاویر*\n"
        "چند تصویر ارسال کنید و توضیح دهید چگونه می‌خواهید ترکیب شوند.\n\n"
        "📐 *نسبت‌های تصویر*\n"
        "• 1:1 - مربع (1024x1024)\n"
        "• 16:9 - افقی عریض\n"
        "• 9:16 - عمودی (استوری)\n"
        "• 4:3 - افقی استاندارد\n"
        "• 3:4 - عمودی\n"
        "• 21:9 - سینمایی\n\n"
        "💡 *نکات مهم*\n"
        "• هر چه توضیح دقیق‌تری بدهید، نتیجه بهتر است\n"
        "• از جزئیات نورپردازی، زاویه دوربین و محیط استفاده کنید\n"
        "• برای متن در تصویر، از گیومه استفاده کنید\n\n"
        "❓ سوالی دارید؟ با /support تماس بگیرید"
    )
    
    await message.answer(help_text, parse_mode="Markdown")


@router.message(F.text == "ℹ️ راهنما")
async def menu_help(message: Message):
    """Handle help menu button."""
    await cmd_help(message)


@router.message(Command("stats"))
async def cmd_stats(message: Message, db: DatabaseManager):
    """
    Handle /stats command - show user statistics.
    
    Args:
        message: Telegram message
        db: Database manager instance
    """
    user_id = message.from_user.id
    
    # Get user data
    user = await db.get_user(user_id)
    stats = await db.get_user_stats(user_id)
    
    if not user or not stats:
        await message.answer("❌ اطلاعات آماری یافت نشد.")
        return
    
    # Reset daily counter if needed
    await db.reset_daily_limit(user_id)
    user = await db.get_user(user_id)
    
    stats_text = (
        "📊 *آمار شما*\n\n"
        f"👤 نام کاربری: @{user.username or 'ندارد'}\n"
        f"📅 تاریخ عضویت: {user.joined_at.strftime('%Y-%m-%d')}\n"
        f"⏰ آخرین فعالیت: {user.last_active.strftime('%Y-%m-%d %H:%M')}\n\n"
        f"🎨 تصاویر ساخته شده: {user.total_generations}\n"
        f"📈 تصاویر امروز: {user.daily_generations}/{settings.max_requests_per_day}\n"
        f"✅ موفق: {stats.successful_generations}\n"
        f"❌ ناموفق: {stats.failed_generations}\n"
        f"🎯 درصد موفقیت: {(stats.successful_generations / max(stats.total_prompts, 1) * 100):.1f}%\n\n"
        f"🪙 توکن مصرف شده: {stats.total_tokens_used:,}\n"
        f"⏱️ میانگین زمان: {stats.avg_generation_time:.2f}s\n"
        f"📐 نسبت محبوب: {stats.favorite_aspect_ratio}"
    )
    
    await message.answer(stats_text, parse_mode="Markdown")


@router.message(F.text == "📊 آمار من")
async def menu_stats(message: Message, db: DatabaseManager):
    """Handle stats menu button."""
    await cmd_stats(message, db)


@router.message(F.text == "⚙️ تنظیمات")
async def menu_settings(message: Message):
    """
    Handle settings menu button.
    
    Args:
        message: Telegram message
    """
    settings_text = (
        "⚙️ *تنظیمات*\n\n"
        "لطفاً یک گزینه را انتخاب کنید:"
    )
    
    await message.answer(
        settings_text,
        parse_mode="Markdown",
        reply_markup=UserKeyboards.settings_menu()
    )


@router.callback_query(F.data == "back_to_main")
async def callback_back_to_main(callback: CallbackQuery):
    """
    Handle back to main menu callback.
    
    Args:
        callback: Callback query
    """
    await callback.message.edit_text(
        "🏠 منوی اصلی\n\nیک گزینه را انتخاب کنید:",
    )
    await callback.answer()


@router.message(F.text == "🔙 بازگشت به منوی اصلی")
async def menu_back(message: Message):
    """Handle back to main menu button."""
    await message.answer(
        "🏠 منوی اصلی\n\nیک گزینه را انتخاب کنید:",
        reply_markup=UserKeyboards.main_menu()
    )


@router.message(Command("support"))
async def cmd_support(message: Message):
    """
    Handle /support command.
    
    Args:
        message: Telegram message
    """
    support_text = (
        "💬 *پشتیبانی*\n\n"
        "برای دریافت پشتیبانی یا گزارش مشکل:\n\n"
        "📧 ایمیل: support@example.com\n"
        "🐛 گیت‌هاب: github.com/amindavodian\n"
        "💬 تلگرام: @YourSupportBot\n\n"
        "⭐️ اگر از ربات راضی هستید، لطفاً به ما ستاره بدهید!"
    )
    
    await message.answer(support_text, parse_mode="Markdown")
