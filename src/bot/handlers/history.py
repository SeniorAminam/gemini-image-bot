"""
Gemini Image Bot - History Handler
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Handler for viewing generation history.
Developed by Amin Davodian
"""

import math

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message
from loguru import logger

from ...database import DatabaseManager
from ..keyboards.user import UserKeyboards

router = Router()

ITEMS_PER_PAGE = 5


@router.message(Command("history"))
@router.message(F.text == "📜 تاریخچه")
async def show_history(message: Message, db: DatabaseManager):
    """
    Show user's generation history.
    
    Args:
        message: Telegram message
        db: Database manager
    """
    user_id = message.from_user.id
    
    # Get first page
    history = await db.get_user_history(user_id, limit=ITEMS_PER_PAGE, offset=0)
    
    if not history:
        await message.answer(
            "📜 تاریخچه شما خالی است!\n\n"
            "هنوز هیچ تصویری ساخته نشده است.",
            reply_markup=UserKeyboards.main_menu()
        )
        return
    
    # Get total count for pagination
    user = await db.get_user(user_id)
    total_items = user.total_generations
    total_pages = math.ceil(total_items / ITEMS_PER_PAGE)
    
    # Format history
    history_text = "📜 *تاریخچه تولید تصاویر شما*\n\n"
    
    for idx, gen in enumerate(history, 1):
        status_emoji = "✅" if gen.success else "❌"
        mode_emoji = {
            "text-to-image": "📝",
            "image-edit": "✏️",
            "multi-image": "🎭"
        }.get(gen.generation_mode, "🎨")
        
        history_text += (
            f"{status_emoji} *#{gen.id}* {mode_emoji}\n"
            f"📝 {gen.prompt[:60]}...\n"
            f"📐 {gen.aspect_ratio} | "
            f"📅 {gen.created_at.strftime('%Y-%m-%d %H:%M')}\n"
        )
        
        if not gen.success and gen.error_message:
            history_text += f"⚠️ خطا: {gen.error_message[:50]}\n"
        
        history_text += "\n"
    
    history_text += f"📄 صفحه 1 از {total_pages}"
    
    await message.answer(
        history_text,
        parse_mode="Markdown",
        reply_markup=UserKeyboards.history_navigation(1, total_pages)
    )


@router.callback_query(F.data.startswith("history_page_"))
async def history_page_navigation(callback: CallbackQuery, db: DatabaseManager):
    """
    Handle history pagination.
    
    Args:
        callback: Callback query
        db: Database manager
    """
    page = int(callback.data.split("_")[-1])
    user_id = callback.from_user.id
    
    offset = (page - 1) * ITEMS_PER_PAGE
    history = await db.get_user_history(user_id, limit=ITEMS_PER_PAGE, offset=offset)
    
    if not history:
        await callback.answer("این صفحه خالی است!", show_alert=True)
        return
    
    # Get total count
    user = await db.get_user(user_id)
    total_items = user.total_generations
    total_pages = math.ceil(total_items / ITEMS_PER_PAGE)
    
    # Format history
    history_text = "📜 *تاریخچه تولید تصاویر شما*\n\n"
    
    for idx, gen in enumerate(history, 1):
        status_emoji = "✅" if gen.success else "❌"
        mode_emoji = {
            "text-to-image": "📝",
            "image-edit": "✏️",
            "multi-image": "🎭"
        }.get(gen.generation_mode, "🎨")
        
        history_text += (
            f"{status_emoji} *#{gen.id}* {mode_emoji}\n"
            f"📝 {gen.prompt[:60]}...\n"
            f"📐 {gen.aspect_ratio} | "
            f"📅 {gen.created_at.strftime('%Y-%m-%d %H:%M')}\n"
        )
        
        if not gen.success and gen.error_message:
            history_text += f"⚠️ خطا: {gen.error_message[:50]}\n"
        
        history_text += "\n"
    
    history_text += f"📄 صفحه {page} از {total_pages}"
    
    await callback.message.edit_text(
        history_text,
        parse_mode="Markdown",
        reply_markup=UserKeyboards.history_navigation(page, total_pages)
    )
    await callback.answer()


@router.callback_query(F.data == "history_info")
async def history_info(callback: CallbackQuery):
    """
    Show history info.
    
    Args:
        callback: Callback query
    """
    await callback.answer(
        "برای مشاهده صفحات مختلف از دکمه‌های ناوبری استفاده کنید.",
        show_alert=False
    )
