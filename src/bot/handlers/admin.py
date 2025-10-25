"""
Gemini Image Bot - Admin Handler
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Handler for admin panel and management.
Developed by Amin Davodian
"""

import math
from datetime import datetime, timedelta

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message
from loguru import logger

from ...database import DatabaseManager
from ...utils import settings
from ..keyboards.admin import AdminKeyboards
from ..keyboards.user import UserKeyboards

router = Router()

USERS_PER_PAGE = 10


class AdminStates(StatesGroup):
    """States for admin operations."""
    waiting_for_broadcast = State()
    waiting_for_user_search = State()


def is_admin(user_id: int) -> bool:
    """
    Check if user is admin.
    
    Args:
        user_id: Telegram user ID
        
    Returns:
        True if admin, False otherwise
    """
    return settings.is_admin(user_id)


@router.message(Command("admin"))
async def cmd_admin(message: Message, db: DatabaseManager):
    """
    Show admin panel.
    
    Args:
        message: Telegram message
        db: Database manager
    """
    if not is_admin(message.from_user.id):
        await message.answer("⛔️ شما دسترسی ادمین ندارید!")
        return
    
    # Log admin access
    await db.add_admin_log(
        admin_id=message.from_user.id,
        action="admin_panel_access",
        details="Accessed admin panel"
    )
    
    admin_text = (
        "🔐 *پنل مدیریت*\n\n"
        f"👤 ادمین: @{message.from_user.username}\n"
        f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        "از منوی زیر یک گزینه را انتخاب کنید:"
    )
    
    await message.answer(
        admin_text,
        parse_mode="Markdown",
        reply_markup=AdminKeyboards.admin_panel()
    )


@router.message(F.text == "📊 آمار کلی")
async def admin_global_stats(message: Message, db: DatabaseManager):
    """
    Show global bot statistics.
    
    Args:
        message: Telegram message
        db: Database manager
    """
    if not is_admin(message.from_user.id):
        return
    
    stats = await db.get_global_stats()
    
    # Calculate success rate
    total_gens = stats["total_generations"]
    success_gens = stats["successful_generations"]
    success_rate = (success_gens / total_gens * 100) if total_gens > 0 else 0
    
    stats_text = (
        "📊 *آمار کلی ربات*\n\n"
        f"👥 کل کاربران: {stats['total_users']:,}\n"
        f"🎨 کل تصاویر: {total_gens:,}\n"
        f"✅ موفق: {success_gens:,}\n"
        f"❌ ناموفق: {total_gens - success_gens:,}\n"
        f"📈 نرخ موفقیت: {success_rate:.1f}%\n"
        f"🪙 کل توکن‌ها: {stats['total_tokens_used']:,}\n\n"
        f"📅 آپدیت: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
    )
    
    await message.answer(
        stats_text,
        parse_mode="Markdown",
        reply_markup=AdminKeyboards.stats_period()
    )
    
    await db.add_admin_log(
        admin_id=message.from_user.id,
        action="view_global_stats",
        details="Viewed global statistics"
    )


@router.message(F.text == "👥 لیست کاربران")
async def admin_user_list(message: Message, db: DatabaseManager):
    """
    Show user list.
    
    Args:
        message: Telegram message
        db: Database manager
    """
    if not is_admin(message.from_user.id):
        return
    
    users = await db.get_all_users(limit=USERS_PER_PAGE, offset=0)
    
    if not users:
        await message.answer("👥 هیچ کاربری یافت نشد!")
        return
    
    user_list_text = "👥 *لیست کاربران*\n\n"
    
    for user in users:
        status = "🚫" if user.is_banned else "✅"
        admin_badge = "👑" if settings.is_admin(user.user_id) else ""
        
        user_list_text += (
            f"{status} {admin_badge} *{user.user_id}*\n"
            f"   @{user.username or 'بدون نام کاربری'}\n"
            f"   {user.first_name or ''} {user.last_name or ''}\n"
            f"   🎨 {user.total_generations} | "
            f"📅 {user.joined_at.strftime('%Y-%m-%d')}\n\n"
        )
    
    user_list_text += "📄 صفحه 1"
    
    await message.answer(
        user_list_text,
        parse_mode="Markdown"
    )
    
    await db.add_admin_log(
        admin_id=message.from_user.id,
        action="view_user_list",
        details="Viewed user list"
    )


@router.message(F.text == "🔍 جستجوی کاربر")
async def admin_search_user_start(message: Message, state: FSMContext):
    """
    Start user search.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    if not is_admin(message.from_user.id):
        return
    
    await state.set_state(AdminStates.waiting_for_user_search)
    await message.answer(
        "🔍 لطفاً ID کاربر، نام کاربری یا نام را وارد کنید:",
        reply_markup=UserKeyboards.cancel_button()
    )


@router.message(AdminStates.waiting_for_user_search)
async def admin_search_user_process(message: Message, state: FSMContext, db: DatabaseManager):
    """
    Process user search.
    
    Args:
        message: Telegram message
        state: FSM context
        db: Database manager
    """
    if message.text == "❌ لغو":
        await state.clear()
        await message.answer("❌ جستجو لغو شد.", reply_markup=AdminKeyboards.admin_panel())
        return
    
    query = message.text.strip()
    
    # Try to find user by ID first
    try:
        user_id = int(query)
        user = await db.get_user(user_id)
        users = [user] if user else []
    except ValueError:
        # Search by username or name
        users = await db.search_users(query)
    
    if not users:
        await message.answer("❌ کاربری یافت نشد!")
        await state.clear()
        return
    
    result_text = f"🔍 نتایج جستجو برای: *{query}*\n\n"
    
    for user in users[:10]:  # Limit to 10 results
        status = "🚫 مسدود" if user.is_banned else "✅ فعال"
        
        result_text += (
            f"👤 *{user.user_id}*\n"
            f"   @{user.username or 'ندارد'}\n"
            f"   {user.first_name or ''} {user.last_name or ''}\n"
            f"   {status}\n"
            f"   🎨 {user.total_generations} تصویر\n"
            f"   📅 {user.joined_at.strftime('%Y-%m-%d')}\n\n"
        )
    
    await message.answer(result_text, parse_mode="Markdown")
    
    # Show management options for first user
    if users:
        await message.answer(
            f"مدیریت کاربر {users[0].user_id}:",
            reply_markup=AdminKeyboards.user_management(
                users[0].user_id,
                users[0].is_banned
            )
        )
    
    await state.clear()
    
    await db.add_admin_log(
        admin_id=message.from_user.id,
        action="search_user",
        details=f"Searched for: {query}"
    )


@router.callback_query(F.data.startswith("admin_ban_"))
async def admin_ban_user(callback: CallbackQuery, db: DatabaseManager):
    """
    Ban a user.
    
    Args:
        callback: Callback query
        db: Database manager
    """
    if not is_admin(callback.from_user.id):
        await callback.answer("⛔️ دسترسی ندارید!", show_alert=True)
        return
    
    target_user_id = int(callback.data.split("_")[-1])
    
    # Update user
    await db.update_user(target_user_id, is_banned=True)
    
    await callback.message.answer(
        f"🚫 کاربر {target_user_id} مسدود شد."
    )
    
    await db.add_admin_log(
        admin_id=callback.from_user.id,
        action="ban_user",
        target_user_id=target_user_id,
        details=f"Banned user {target_user_id}"
    )
    
    await callback.answer("✅ کاربر مسدود شد.")


@router.callback_query(F.data.startswith("admin_unban_"))
async def admin_unban_user(callback: CallbackQuery, db: DatabaseManager):
    """
    Unban a user.
    
    Args:
        callback: Callback query
        db: Database manager
    """
    if not is_admin(callback.from_user.id):
        await callback.answer("⛔️ دسترسی ندارید!", show_alert=True)
        return
    
    target_user_id = int(callback.data.split("_")[-1])
    
    # Update user
    await db.update_user(target_user_id, is_banned=False)
    
    await callback.message.answer(
        f"✅ مسدودیت کاربر {target_user_id} رفع شد."
    )
    
    await db.add_admin_log(
        admin_id=callback.from_user.id,
        action="unban_user",
        target_user_id=target_user_id,
        details=f"Unbanned user {target_user_id}"
    )
    
    await callback.answer("✅ مسدودیت رفع شد.")


@router.callback_query(F.data.startswith("admin_reset_"))
async def admin_reset_limit(callback: CallbackQuery, db: DatabaseManager):
    """
    Reset user's daily limit.
    
    Args:
        callback: Callback query
        db: Database manager
    """
    if not is_admin(callback.from_user.id):
        await callback.answer("⛔️ دسترسی ندارید!", show_alert=True)
        return
    
    target_user_id = int(callback.data.split("_")[-1])
    
    # Reset limit
    await db.update_user(
        target_user_id,
        daily_generations=0,
        last_reset_date=datetime.utcnow()
    )
    
    await callback.message.answer(
        f"🔄 محدودیت روزانه کاربر {target_user_id} ریست شد."
    )
    
    await db.add_admin_log(
        admin_id=callback.from_user.id,
        action="reset_daily_limit",
        target_user_id=target_user_id,
        details=f"Reset daily limit for user {target_user_id}"
    )
    
    await callback.answer("✅ محدودیت ریست شد.")


@router.message(F.text == "📣 ارسال پیام همگانی")
async def admin_broadcast_start(message: Message, state: FSMContext):
    """
    Start broadcast message.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    if not is_admin(message.from_user.id):
        return
    
    await state.set_state(AdminStates.waiting_for_broadcast)
    await message.answer(
        "📣 پیام خود را برای ارسال به همه کاربران وارد کنید:",
        reply_markup=UserKeyboards.cancel_button()
    )


@router.message(AdminStates.waiting_for_broadcast)
async def admin_broadcast_confirm(message: Message, state: FSMContext):
    """
    Confirm broadcast message.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    if message.text == "❌ لغو":
        await state.clear()
        await message.answer("❌ ارسال لغو شد.", reply_markup=AdminKeyboards.admin_panel())
        return
    
    await state.update_data(broadcast_message=message.text)
    
    await message.answer(
        f"📣 *پیش‌نمایش پیام:*\n\n{message.text}\n\n"
        "آیا مطمئن هستید که می‌خواهید این پیام را به همه کاربران ارسال کنید؟",
        parse_mode="Markdown",
        reply_markup=AdminKeyboards.broadcast_confirm()
    )


@router.callback_query(F.data == "broadcast_confirm")
async def admin_broadcast_send(callback: CallbackQuery, state: FSMContext, db: DatabaseManager):
    """
    Send broadcast message.
    
    Args:
        callback: Callback query
        state: FSM context
        db: Database manager
    """
    if not is_admin(callback.from_user.id):
        await callback.answer("⛔️ دسترسی ندارید!", show_alert=True)
        return
    
    data = await state.get_data()
    broadcast_msg = data.get("broadcast_message")
    
    if not broadcast_msg:
        await callback.answer("❌ پیامی یافت نشد!", show_alert=True)
        return
    
    # Get all users
    users = await db.get_all_users(limit=10000)
    
    success_count = 0
    fail_count = 0
    
    status_msg = await callback.message.answer(
        f"📤 در حال ارسال به {len(users)} کاربر...\n"
        f"✅ موفق: {success_count} | ❌ ناموفق: {fail_count}"
    )
    
    for idx, user in enumerate(users):
        if user.is_banned:
            continue
        
        try:
            await callback.bot.send_message(user.user_id, broadcast_msg)
            success_count += 1
        except Exception as e:
            logger.warning(f"Failed to send broadcast to {user.user_id}: {str(e)}")
            fail_count += 1
        
        # Update status every 10 users
        if (idx + 1) % 10 == 0:
            await status_msg.edit_text(
                f"📤 در حال ارسال به {len(users)} کاربر...\n"
                f"✅ موفق: {success_count} | ❌ ناموفق: {fail_count}"
            )
    
    await status_msg.edit_text(
        f"✅ ارسال کامل شد!\n\n"
        f"📊 گزارش:\n"
        f"✅ موفق: {success_count}\n"
        f"❌ ناموفق: {fail_count}\n"
        f"📈 کل: {len(users)}"
    )
    
    await db.add_admin_log(
        admin_id=callback.from_user.id,
        action="broadcast_message",
        details=f"Sent to {success_count} users, {fail_count} failed"
    )
    
    await state.clear()
    await callback.answer("✅ ارسال انجام شد!")


@router.callback_query(F.data == "broadcast_cancel")
async def admin_broadcast_cancel(callback: CallbackQuery, state: FSMContext):
    """
    Cancel broadcast.
    
    Args:
        callback: Callback query
        state: FSM context
    """
    await state.clear()
    await callback.message.edit_text("❌ ارسال همگانی لغو شد.")
    await callback.answer()


@router.message(F.text == "📜 لاگ‌های مدیریتی")
async def admin_logs(message: Message, db: DatabaseManager):
    """
    Show admin logs.
    
    Args:
        message: Telegram message
        db: Database manager
    """
    if not is_admin(message.from_user.id):
        return
    
    logs = await db.get_admin_logs(limit=20)
    
    if not logs:
        await message.answer("📜 لاگی یافت نشد!")
        return
    
    logs_text = "📜 *لاگ‌های مدیریتی (20 تای آخر)*\n\n"
    
    for log in logs:
        logs_text += (
            f"🔹 *{log.action}*\n"
            f"   👤 ادمین: {log.admin_id}\n"
        )
        
        if log.target_user_id:
            logs_text += f"   🎯 کاربر: {log.target_user_id}\n"
        
        logs_text += (
            f"   📅 {log.created_at.strftime('%Y-%m-%d %H:%M')}\n"
            f"   📝 {log.details or 'بدون جزئیات'}\n\n"
        )
    
    await message.answer(logs_text, parse_mode="Markdown")


@router.callback_query(F.data == "admin_back")
async def admin_back(callback: CallbackQuery):
    """
    Back to admin panel.
    
    Args:
        callback: Callback query
    """
    await callback.message.edit_text("🔐 پنل مدیریت\n\nیک گزینه را انتخاب کنید:")
    await callback.answer()
