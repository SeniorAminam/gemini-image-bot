"""
Gemini Image Bot - Gemini API Service
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Service for interacting with Google Gemini API for image generation.
Developed by Amin Davodian
"""

from io import BytesIO
from typing import List, Optional, Tuple

from google import genai
from google.genai import types
from loguru import logger
from PIL import Image


class GeminiService:
    """
    Service class for Google Gemini API interactions.
    
    Handles text-to-image, image-to-image, and multi-image generation
    using Gemini 2.5 Flash Image model.
    """

    # Available aspect ratios and their resolutions
    ASPECT_RATIOS = {
        "1:1": "1024x1024",
        "2:3": "832x1248",
        "3:2": "1248x832",
        "3:4": "864x1184",
        "4:3": "1184x864",
        "4:5": "896x1152",
        "5:4": "1152x896",
        "9:16": "768x1344",
        "16:9": "1344x768",
        "21:9": "1536x672",
    }

    # Tokens per image (flat rate up to 1024x1024px)
    TOKENS_PER_IMAGE = 1290

    def __init__(self, api_key: str):
        """
        Initialize Gemini service.
        
        Args:
            api_key: Google Gemini API key
        """
        self.api_key = api_key
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash-image"
        logger.info("Gemini service initialized")

    async def generate_text_to_image(
        self,
        prompt: str,
        aspect_ratio: str = "1:1",
        response_modality: List[str] = ["Text", "Image"],
    ) -> Tuple[Optional[bytes], Optional[str], bool]:
        """
        Generate image from text prompt.
        
        Args:
            prompt: Text description for image generation
            aspect_ratio: Desired aspect ratio (default: 1:1)
            response_modality: Response types (Text, Image, or both)
            
        Returns:
            Tuple of (image_bytes, text_response, success)
        """
        try:
            logger.info(f"Generating image with prompt: {prompt[:50]}...")
            
            # Validate aspect ratio
            if aspect_ratio not in self.ASPECT_RATIOS:
                logger.warning(f"Invalid aspect ratio {aspect_ratio}, using 1:1")
                aspect_ratio = "1:1"

            # Generate content
            response = self.client.models.generate_content(
                model=self.model,
                contents=[prompt],
                config=types.GenerateContentConfig(
                    response_modalities=response_modality,
                    image_config=types.ImageConfig(
                        aspect_ratio=aspect_ratio,
                    ),
                ),
            )

            image_bytes = None
            text_response = None

            # Extract response parts
            for part in response.candidates[0].content.parts:
                if part.text is not None:
                    text_response = part.text
                    logger.debug(f"Generated text: {text_response[:100]}")
                elif part.inline_data is not None:
                    image_bytes = part.inline_data.data
                    logger.info(f"Generated image size: {len(image_bytes)} bytes")

            if image_bytes:
                logger.success("Image generation successful")
                return image_bytes, text_response, True
            else:
                logger.warning("No image generated in response")
                return None, text_response, False

        except Exception as e:
            logger.error(f"Error generating image: {str(e)}")
            return None, None, False

    async def generate_image_to_image(
        self,
        prompt: str,
        input_images: List[bytes],
        aspect_ratio: str = "1:1",
    ) -> Tuple[Optional[bytes], Optional[str], bool]:
        """
        Generate/edit image from text and input images.
        
        Args:
            prompt: Text description for image editing
            input_images: List of input image bytes
            aspect_ratio: Desired aspect ratio
            
        Returns:
            Tuple of (image_bytes, text_response, success)
        """
        try:
            logger.info(f"Editing image with {len(input_images)} input(s)")
            
            # Validate aspect ratio
            if aspect_ratio not in self.ASPECT_RATIOS:
                aspect_ratio = "1:1"

            # Prepare content (prompt + images)
            contents = [prompt]
            for img_bytes in input_images:
                try:
                    img = Image.open(BytesIO(img_bytes))
                    contents.append(img)
                except Exception as e:
                    logger.error(f"Error loading input image: {str(e)}")
                    return None, None, False

            # Generate content
            response = self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=types.GenerateContentConfig(
                    image_config=types.ImageConfig(
                        aspect_ratio=aspect_ratio,
                    ),
                ),
            )

            image_bytes = None
            text_response = None

            # Extract response parts
            for part in response.candidates[0].content.parts:
                if part.text is not None:
                    text_response = part.text
                elif part.inline_data is not None:
                    image_bytes = part.inline_data.data

            if image_bytes:
                logger.success("Image editing successful")
                return image_bytes, text_response, True
            else:
                logger.warning("No image generated in editing response")
                return None, text_response, False

        except Exception as e:
            logger.error(f"Error editing image: {str(e)}")
            return None, None, False

    async def generate_multi_image(
        self,
        prompt: str,
        input_images: List[bytes],
        aspect_ratio: str = "1:1",
    ) -> Tuple[Optional[bytes], Optional[str], bool]:
        """
        Compose new image from multiple input images.
        
        This is an alias for generate_image_to_image but semantically
        used for composition tasks.
        
        Args:
            prompt: Text description for image composition
            input_images: List of input image bytes (2-3 recommended)
            aspect_ratio: Desired aspect ratio
            
        Returns:
            Tuple of (image_bytes, text_response, success)
        """
        logger.info(f"Composing image from {len(input_images)} sources")
        return await self.generate_image_to_image(prompt, input_images, aspect_ratio)

    def save_image(self, image_bytes: bytes, output_path: str) -> bool:
        """
        Save image bytes to file.
        
        Args:
            image_bytes: Image data as bytes
            output_path: Path to save image
            
        Returns:
            True if saved successfully, False otherwise
        """
        try:
            image = Image.open(BytesIO(image_bytes))
            image.save(output_path)
            logger.info(f"Image saved to {output_path}")
            return True
        except Exception as e:
            logger.error(f"Error saving image: {str(e)}")
            return False

    def validate_image(self, image_bytes: bytes, max_size_mb: int = 10) -> bool:
        """
        Validate image size and format.
        
        Args:
            image_bytes: Image data as bytes
            max_size_mb: Maximum allowed size in MB
            
        Returns:
            True if valid, False otherwise
        """
        try:
            # Check file size
            size_mb = len(image_bytes) / (1024 * 1024)
            if size_mb > max_size_mb:
                logger.warning(f"Image too large: {size_mb:.2f}MB > {max_size_mb}MB")
                return False

            # Try to open image
            img = Image.open(BytesIO(image_bytes))
            img.verify()
            
            logger.info(f"Image validated: {img.format}, {img.size}")
            return True

        except Exception as e:
            logger.error(f"Image validation failed: {str(e)}")
            return False

    @staticmethod
    def get_aspect_ratio_description(aspect_ratio: str) -> str:
        """
        Get human-readable description of aspect ratio.
        
        Args:
            aspect_ratio: Aspect ratio string (e.g., "16:9")
            
        Returns:
            Description string
        """
        descriptions = {
            "1:1": "مربع (Square)",
            "2:3": "عمودی (Portrait 2:3)",
            "3:2": "افقی (Landscape 3:2)",
            "3:4": "عمودی (Portrait 3:4)",
            "4:3": "افقی (Landscape 4:3)",
            "4:5": "عمودی (Portrait 4:5)",
            "5:4": "افقی (Landscape 5:4)",
            "9:16": "عمودی (Portrait 9:16)",
            "16:9": "افقی (Landscape 16:9)",
            "21:9": "سینمایی (Cinematic 21:9)",
        }
        return descriptions.get(aspect_ratio, "نامشخص")

    @staticmethod
    def get_available_ratios() -> List[str]:
        """
        Get list of all available aspect ratios.
        
        Returns:
            List of aspect ratio strings
        """
        return list(GeminiService.ASPECT_RATIOS.keys())
