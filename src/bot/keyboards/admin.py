"""
Gemini Image Bot - Admin Keyboards
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Keyboards for admin panel.
Developed by Amin Davodian
"""

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup


class AdminKeyboards:
    """Admin panel keyboards."""

    @staticmethod
    def admin_panel() -> ReplyKeyboardMarkup:
        """
        Admin panel main menu.
        
        Returns:
            ReplyKeyboardMarkup with admin options
        """
        keyboard = [
            [
                KeyboardButton(text="📊 آمار کلی"),
                KeyboardButton(text="👥 لیست کاربران"),
            ],
            [
                KeyboardButton(text="📜 لاگ‌های مدیریتی"),
                KeyboardButton(text="🔍 جستجوی کاربر"),
            ],
            [
                KeyboardButton(text="📣 ارسال پیام همگانی"),
                KeyboardButton(text="⚙️ تنظیمات سیستم"),
            ],
            [
                KeyboardButton(text="🔙 بازگشت به منوی اصلی"),
            ],
        ]
        return ReplyKeyboardMarkup(
            keyboard=keyboard,
            resize_keyboard=True,
        )

    @staticmethod
    def user_management(user_id: int, is_banned: bool = False) -> InlineKeyboardMarkup:
        """
        User management keyboard.
        
        Args:
            user_id: Target user ID
            is_banned: Whether user is currently banned
            
        Returns:
            InlineKeyboardMarkup with user management options
        """
        ban_text = "🔓 رفع مسدودی" if is_banned else "🚫 مسدود کردن"
        ban_action = "unban" if is_banned else "ban"
        
        keyboard = [
            [
                InlineKeyboardButton(
                    text="📊 آمار کاربر",
                    callback_data=f"admin_stats_{user_id}"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="📜 تاریخچه کاربر",
                    callback_data=f"admin_history_{user_id}"
                ),
            ],
            [
                InlineKeyboardButton(
                    text=ban_text,
                    callback_data=f"admin_{ban_action}_{user_id}"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🔄 ریست محدودیت روزانه",
                    callback_data=f"admin_reset_{user_id}"
                ),
            ],
            [
                InlineKeyboardButton(text="🔙 بازگشت", callback_data="admin_back"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def stats_period() -> InlineKeyboardMarkup:
        """
        Statistics period selection keyboard.
        
        Returns:
            InlineKeyboardMarkup with period options
        """
        keyboard = [
            [
                InlineKeyboardButton(text="📅 امروز", callback_data="stats_today"),
                InlineKeyboardButton(text="📅 این هفته", callback_data="stats_week"),
            ],
            [
                InlineKeyboardButton(text="📅 این ماه", callback_data="stats_month"),
                InlineKeyboardButton(text="📅 همه", callback_data="stats_all"),
            ],
            [
                InlineKeyboardButton(text="🔙 بازگشت", callback_data="admin_back"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def broadcast_confirm() -> InlineKeyboardMarkup:
        """
        Broadcast confirmation keyboard.
        
        Returns:
            InlineKeyboardMarkup with confirm/cancel buttons
        """
        keyboard = [
            [
                InlineKeyboardButton(
                    text="✅ ارسال به همه",
                    callback_data="broadcast_confirm"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="❌ لغو",
                    callback_data="broadcast_cancel"
                ),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def pagination(page: int, total_pages: int, prefix: str) -> InlineKeyboardMarkup:
        """
        Generic pagination keyboard.
        
        Args:
            page: Current page
            total_pages: Total pages
            prefix: Callback data prefix
            
        Returns:
            InlineKeyboardMarkup with pagination buttons
        """
        keyboard = []
        
        nav_row = []
        if page > 1:
            nav_row.append(
                InlineKeyboardButton(
                    text="⬅️ قبلی",
                    callback_data=f"{prefix}_page_{page-1}"
                )
            )
        
        nav_row.append(
            InlineKeyboardButton(
                text=f"{page}/{total_pages}",
                callback_data=f"{prefix}_info"
            )
        )
        
        if page < total_pages:
            nav_row.append(
                InlineKeyboardButton(
                    text="➡️ بعدی",
                    callback_data=f"{prefix}_page_{page+1}"
                )
            )
        
        if nav_row:
            keyboard.append(nav_row)
        
        keyboard.append([
            InlineKeyboardButton(text="🔙 بازگشت", callback_data="admin_back")
        ])
        
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def system_settings() -> InlineKeyboardMarkup:
        """
        System settings keyboard.
        
        Returns:
            InlineKeyboardMarkup with system settings options
        """
        keyboard = [
            [
                InlineKeyboardButton(
                    text="🔢 تنظیم محدودیت روزانه",
                    callback_data="sys_daily_limit"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="⏱️ تنظیم محدودیت ساعتی",
                    callback_data="sys_hourly_limit"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🎨 تنظیم aspect ratio پیش‌فرض",
                    callback_data="sys_default_ratio"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🗄️ پاکسازی دیتابیس",
                    callback_data="sys_cleanup_db"
                ),
            ],
            [
                InlineKeyboardButton(text="🔙 بازگشت", callback_data="admin_back"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)
