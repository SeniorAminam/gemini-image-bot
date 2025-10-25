"""
Gemini Image Bot - Image Generation Handler
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Handler for image generation, editing, and composition.
Developed by Amin Davodian
"""

import asyncio
from io import BytesIO
from time import time
from typing import Dict, List

from aiogram import F, Router
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import BufferedInputFile, CallbackQuery, Message
from loguru import logger

from ...database import DatabaseManager
from ...services import GeminiService
from ...utils import settings
from ..keyboards.user import UserKeyboards

router = Router()


class ImageGenerationStates(StatesGroup):
    """States for image generation flow."""
    waiting_for_prompt = State()
    waiting_for_image = State()
    waiting_for_edit_prompt = State()
    waiting_for_multi_images = State()
    waiting_for_compose_prompt = State()


# Temporary storage for images during generation
user_images: Dict[int, List[bytes]] = {}


@router.message(F.text == "🎨 ساخت تصویر")
async def start_text_to_image(message: Message, state: FSMContext):
    """
    Start text-to-image generation flow.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    await state.clear()
    await state.set_state(ImageGenerationStates.waiting_for_prompt)
    
    prompt_text = (
        "🎨 *ساخت تصویر از متن*\n\n"
        "لطفاً توضیح دقیقی از تصویری که می‌خواهید بنویسید.\n\n"
        "💡 *نکات*:\n"
        "• هر چه جزئیات بیشتری بدهید، نتیجه بهتر است\n"
        "• از واژه‌های توصیفی استفاده کنید\n"
        "• محیط، نورپردازی و زاویه دید را مشخص کنید\n\n"
        "📌 *مثال*:\n"
        "_A photorealistic close-up of a nano banana in a fancy restaurant, "
        "illuminated by warm candlelight, with elegant table setting in the background_\n\n"
        "ابتدا نسبت تصویر را انتخاب کنید:"
    )
    
    await message.answer(
        prompt_text,
        parse_mode="Markdown",
        reply_markup=UserKeyboards.aspect_ratio_menu()
    )


@router.callback_query(F.data.startswith("ratio_"))
async def select_aspect_ratio(callback: CallbackQuery, state: FSMContext):
    """
    Handle aspect ratio selection.
    
    Args:
        callback: Callback query
        state: FSM context
    """
    aspect_ratio = callback.data.split("_")[1]
    await state.update_data(aspect_ratio=aspect_ratio)
    
    ratio_desc = GeminiService.get_aspect_ratio_description(aspect_ratio)
    
    await callback.message.edit_text(
        f"✅ نسبت تصویر انتخاب شد: *{aspect_ratio}* ({ratio_desc})\n\n"
        "حالا توضیح تصویر مورد نظرتان را بنویسید:",
        parse_mode="Markdown"
    )
    await callback.answer()


@router.message(StateFilter(ImageGenerationStates.waiting_for_prompt))
async def process_text_to_image(
    message: Message,
    state: FSMContext,
    db: DatabaseManager,
    gemini: GeminiService
):
    """
    Process text-to-image generation.
    
    Args:
        message: Telegram message
        state: FSM context
        db: Database manager
        gemini: Gemini service
    """
    if message.text == "❌ لغو":
        await state.clear()
        await message.answer(
            "❌ عملیات لغو شد.",
            reply_markup=UserKeyboards.main_menu()
        )
        return
    
    user_id = message.from_user.id
    prompt = message.text
    
    # Get aspect ratio from state
    data = await state.get_data()
    aspect_ratio = data.get("aspect_ratio", settings.default_aspect_ratio)
    
    # Check daily limit
    await db.reset_daily_limit(user_id)
    user = await db.get_user(user_id)
    
    if user.daily_generations >= settings.max_requests_per_day:
        await message.answer(
            f"⚠️ شما به محدودیت روزانه رسیده‌اید!\n"
            f"امروز {user.daily_generations}/{settings.max_requests_per_day} تصویر ساخته‌اید.\n"
            "لطفاً فردا دوباره تلاش کنید."
        )
        await state.clear()
        return
    
    # Show processing message
    processing_msg = await message.answer(
        "⏳ در حال ساخت تصویر...\n"
        "لطفاً کمی صبر کنید."
    )
    
    start_time = time()
    
    try:
        # Generate image
        image_bytes, text_response, success = await gemini.generate_text_to_image(
            prompt=prompt,
            aspect_ratio=aspect_ratio
        )
        
        generation_time = time() - start_time
        
        if success and image_bytes:
            # Send image
            image_file = BufferedInputFile(image_bytes, filename="generated_image.png")
            
            caption = (
                f"✅ تصویر با موفقیت ساخته شد!\n\n"
                f"📝 پرامپت: {prompt[:100]}...\n"
                f"📐 نسبت: {aspect_ratio}\n"
                f"⏱️ زمان: {generation_time:.2f}s"
            )
            
            if text_response:
                caption += f"\n\n💬 {text_response}"
            
            await message.answer_photo(
                photo=image_file,
                caption=caption
            )
            
            # Update database
            await db.increment_generation_count(user_id)
            await db.add_generation(
                user_id=user_id,
                prompt=prompt,
                success=True,
                aspect_ratio=aspect_ratio,
                generation_mode="text-to-image",
                file_size=len(image_bytes),
                tokens_used=GeminiService.TOKENS_PER_IMAGE
            )
            await db.update_user_stats(
                user_id=user_id,
                success=True,
                tokens_used=GeminiService.TOKENS_PER_IMAGE,
                generation_time=generation_time
            )
            
            logger.success(
                f"User {user_id} successfully generated image: {prompt[:50]}"
            )
        else:
            # Generation failed
            await message.answer(
                "❌ متأسفانه ساخت تصویر با خطا مواجه شد.\n"
                "لطفاً دوباره تلاش کنید یا پرامپت را تغییر دهید."
            )
            
            await db.add_generation(
                user_id=user_id,
                prompt=prompt,
                success=False,
                error_message="No image generated",
                generation_mode="text-to-image"
            )
            await db.update_user_stats(
                user_id=user_id,
                success=False,
                tokens_used=0,
                generation_time=generation_time
            )
        
        await processing_msg.delete()
        
    except Exception as e:
        logger.error(f"Error in text-to-image generation: {str(e)}")
        await message.answer(
            f"❌ خطا در ساخت تصویر: {str(e)}"
        )
        await db.add_generation(
            user_id=user_id,
            prompt=prompt,
            success=False,
            error_message=str(e),
            generation_mode="text-to-image"
        )
        await processing_msg.delete()
    
    await state.clear()
    await message.answer(
        "تمام شد! می‌خواهید تصویر دیگری بسازید؟",
        reply_markup=UserKeyboards.main_menu()
    )


@router.message(F.text == "📝 ویرایش تصویر")
async def start_image_editing(message: Message, state: FSMContext):
    """
    Start image editing flow.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    await state.clear()
    user_images[message.from_user.id] = []
    await state.set_state(ImageGenerationStates.waiting_for_image)
    
    edit_text = (
        "📝 *ویرایش تصویر*\n\n"
        "لطفاً تصویری که می‌خواهید ویرایش کنید را ارسال کنید.\n\n"
        "💡 *قابلیت‌ها*:\n"
        "• اضافه/حذف المان‌ها\n"
        "• تغییر رنگ و استایل\n"
        "• تغییر پس‌زمینه\n"
        "• تغییر نورپردازی\n\n"
        "📌 تصویر خود را ارسال کنید:"
    )
    
    await message.answer(
        edit_text,
        parse_mode="Markdown",
        reply_markup=UserKeyboards.cancel_button()
    )


@router.message(
    StateFilter(ImageGenerationStates.waiting_for_image),
    F.photo
)
async def receive_image_for_editing(message: Message, state: FSMContext):
    """
    Receive image for editing.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    user_id = message.from_user.id
    
    # Get largest photo
    photo = message.photo[-1]
    file = await message.bot.download(photo.file_id)
    image_bytes = file.read()
    
    # Store image
    if user_id not in user_images:
        user_images[user_id] = []
    user_images[user_id].append(image_bytes)
    
    await state.set_state(ImageGenerationStates.waiting_for_edit_prompt)
    
    await message.answer(
        "✅ تصویر دریافت شد!\n\n"
        "حالا توضیح دهید چه تغییری می‌خواهید:\n\n"
        "مثال: _این گربه را در یک رستوران لوکس قرار بده و یک کلاه جادوگر روی سرش بگذار_",
        parse_mode="Markdown",
        reply_markup=UserKeyboards.aspect_ratio_menu()
    )


@router.message(StateFilter(ImageGenerationStates.waiting_for_edit_prompt))
async def process_image_editing(
    message: Message,
    state: FSMContext,
    db: DatabaseManager,
    gemini: GeminiService
):
    """
    Process image editing.
    
    Args:
        message: Telegram message
        state: FSM context
        db: Database manager
        gemini: Gemini service
    """
    if message.text == "❌ لغو":
        user_images.pop(message.from_user.id, None)
        await state.clear()
        await message.answer(
            "❌ عملیات لغو شد.",
            reply_markup=UserKeyboards.main_menu()
        )
        return
    
    user_id = message.from_user.id
    prompt = message.text
    
    # Get images
    input_images = user_images.get(user_id, [])
    if not input_images:
        await message.answer("❌ تصویری یافت نشد! لطفاً دوباره شروع کنید.")
        await state.clear()
        return
    
    # Get aspect ratio
    data = await state.get_data()
    aspect_ratio = data.get("aspect_ratio", settings.default_aspect_ratio)
    
    processing_msg = await message.answer("⏳ در حال ویرایش تصویر...")
    
    start_time = time()
    
    try:
        image_bytes, text_response, success = await gemini.generate_image_to_image(
            prompt=prompt,
            input_images=input_images,
            aspect_ratio=aspect_ratio
        )
        
        generation_time = time() - start_time
        
        if success and image_bytes:
            image_file = BufferedInputFile(image_bytes, filename="edited_image.png")
            
            caption = (
                f"✅ تصویر ویرایش شد!\n\n"
                f"📝 درخواست: {prompt[:100]}...\n"
                f"⏱️ زمان: {generation_time:.2f}s"
            )
            
            await message.answer_photo(photo=image_file, caption=caption)
            
            await db.increment_generation_count(user_id)
            await db.add_generation(
                user_id=user_id,
                prompt=prompt,
                success=True,
                aspect_ratio=aspect_ratio,
                generation_mode="image-edit",
                input_images_count=len(input_images),
                file_size=len(image_bytes),
                tokens_used=GeminiService.TOKENS_PER_IMAGE
            )
            await db.update_user_stats(
                user_id=user_id,
                success=True,
                tokens_used=GeminiService.TOKENS_PER_IMAGE,
                generation_time=generation_time
            )
        else:
            await message.answer("❌ ویرایش تصویر با خطا مواجه شد.")
            await db.add_generation(
                user_id=user_id,
                prompt=prompt,
                success=False,
                error_message="Edit failed",
                generation_mode="image-edit"
            )
        
        await processing_msg.delete()
        
    except Exception as e:
        logger.error(f"Error in image editing: {str(e)}")
        await message.answer(f"❌ خطا: {str(e)}")
        await processing_msg.delete()
    
    # Cleanup
    user_images.pop(user_id, None)
    await state.clear()
    await message.answer(
        "تمام شد!",
        reply_markup=UserKeyboards.main_menu()
    )


@router.message(Command("cancel"))
@router.message(F.text == "❌ لغو")
async def cancel_operation(message: Message, state: FSMContext):
    """
    Cancel current operation.
    
    Args:
        message: Telegram message
        state: FSM context
    """
    user_images.pop(message.from_user.id, None)
    await state.clear()
    await message.answer(
        "❌ عملیات لغو شد.",
        reply_markup=UserKeyboards.main_menu()
    )
