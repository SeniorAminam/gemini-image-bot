"""
Gemini Image Bot - User Keyboards
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Keyboards for user interface.
Developed by Amin Davodian
"""

from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


class UserKeyboards:
    """User interface keyboards."""

    @staticmethod
    def main_menu() -> ReplyKeyboardMarkup:
        """
        Main menu keyboard.
        
        Returns:
            ReplyKeyboardMarkup with main options
        """
        keyboard = [
            [
                KeyboardButton(text="🎨 ساخت تصویر"),
                KeyboardButton(text="📝 ویرایش تصویر"),
            ],
            [
                KeyboardButton(text="📊 آمار من"),
                KeyboardButton(text="📜 تاریخچه"),
            ],
            [
                KeyboardButton(text="ℹ️ راهنما"),
                KeyboardButton(text="⚙️ تنظیمات"),
            ],
        ]
        return ReplyKeyboardMarkup(
            keyboard=keyboard,
            resize_keyboard=True,
            input_field_placeholder="یک گزینه را انتخاب کنید...",
        )

    @staticmethod
    def aspect_ratio_menu() -> InlineKeyboardMarkup:
        """
        Aspect ratio selection keyboard.
        
        Returns:
            InlineKeyboardMarkup with aspect ratio options
        """
        keyboard = [
            [
                InlineKeyboardButton(text="1:1 مربع", callback_data="ratio_1:1"),
                InlineKeyboardButton(text="16:9 افقی", callback_data="ratio_16:9"),
            ],
            [
                InlineKeyboardButton(text="9:16 عمودی", callback_data="ratio_9:16"),
                InlineKeyboardButton(text="4:3 افقی", callback_data="ratio_4:3"),
            ],
            [
                InlineKeyboardButton(text="3:4 عمودی", callback_data="ratio_3:4"),
                InlineKeyboardButton(text="21:9 سینمایی", callback_data="ratio_21:9"),
            ],
            [
                InlineKeyboardButton(text="🔙 بازگشت", callback_data="back_to_main"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def generation_mode_menu() -> InlineKeyboardMarkup:
        """
        Generation mode selection keyboard.
        
        Returns:
            InlineKeyboardMarkup with generation modes
        """
        keyboard = [
            [
                InlineKeyboardButton(
                    text="📝 متن به تصویر",
                    callback_data="mode_text_to_image"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🖼️ ویرایش تصویر",
                    callback_data="mode_edit_image"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🎭 ترکیب تصاویر",
                    callback_data="mode_compose_images"
                ),
            ],
            [
                InlineKeyboardButton(text="🔙 بازگشت", callback_data="back_to_main"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def cancel_button() -> ReplyKeyboardMarkup:
        """
        Cancel keyboard.
        
        Returns:
            ReplyKeyboardMarkup with cancel button
        """
        keyboard = [[KeyboardButton(text="❌ لغو")]]
        return ReplyKeyboardMarkup(
            keyboard=keyboard,
            resize_keyboard=True,
        )

    @staticmethod
    def history_navigation(page: int, total_pages: int) -> InlineKeyboardMarkup:
        """
        History navigation keyboard.
        
        Args:
            page: Current page number
            total_pages: Total number of pages
            
        Returns:
            InlineKeyboardMarkup with navigation buttons
        """
        keyboard = []
        
        # Navigation row
        nav_row = []
        if page > 1:
            nav_row.append(
                InlineKeyboardButton(text="⬅️ قبلی", callback_data=f"history_page_{page-1}")
            )
        
        nav_row.append(
            InlineKeyboardButton(text=f"📄 {page}/{total_pages}", callback_data="history_info")
        )
        
        if page < total_pages:
            nav_row.append(
                InlineKeyboardButton(text="➡️ بعدی", callback_data=f"history_page_{page+1}")
            )
        
        keyboard.append(nav_row)
        keyboard.append([
            InlineKeyboardButton(text="🔙 بازگشت", callback_data="back_to_main")
        ])
        
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def settings_menu() -> InlineKeyboardMarkup:
        """
        Settings menu keyboard.
        
        Returns:
            InlineKeyboardMarkup with settings options
        """
        keyboard = [
            [
                InlineKeyboardButton(
                    text="📐 نسبت تصویر پیش‌فرض",
                    callback_data="settings_aspect_ratio"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🔔 اعلان‌ها",
                    callback_data="settings_notifications"
                ),
            ],
            [
                InlineKeyboardButton(
                    text="🌐 زبان",
                    callback_data="settings_language"
                ),
            ],
            [
                InlineKeyboardButton(text="🔙 بازگشت", callback_data="back_to_main"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)

    @staticmethod
    def confirm_action(action: str) -> InlineKeyboardMarkup:
        """
        Confirmation keyboard.
        
        Args:
            action: Action identifier
            
        Returns:
            InlineKeyboardMarkup with yes/no buttons
        """
        keyboard = [
            [
                InlineKeyboardButton(text="✅ بله", callback_data=f"confirm_{action}"),
                InlineKeyboardButton(text="❌ خیر", callback_data=f"cancel_{action}"),
            ],
        ]
        return InlineKeyboardMarkup(inline_keyboard=keyboard)
