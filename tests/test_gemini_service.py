"""
Gemini Image Bot - Gemini Service Tests
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: 2025-10-25

Unit tests for Gemini service.
Developed by Amin Davodian
"""

import pytest
from unittest.mock import Mock, patch, AsyncMock
from io import BytesIO
from PIL import Image

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.services.gemini_service import GeminiService


@pytest.fixture
def gemini_service():
    """Create GeminiService instance for testing."""
    return GeminiService(api_key="test_api_key")


def test_gemini_service_initialization(gemini_service):
    """Test that GeminiService initializes correctly."""
    assert gemini_service.api_key == "test_api_key"
    assert gemini_service.model == "gemini-2.5-flash-image"
    assert gemini_service.TOKENS_PER_IMAGE == 1290


def test_aspect_ratios_available():
    """Test that all aspect ratios are defined."""
    ratios = GeminiService.ASPECT_RATIOS
    
    assert "1:1" in ratios
    assert "16:9" in ratios
    assert "9:16" in ratios
    assert ratios["1:1"] == "1024x1024"
    assert ratios["16:9"] == "1344x768"


def test_get_available_ratios():
    """Test getting list of available aspect ratios."""
    ratios = GeminiService.get_available_ratios()
    
    assert isinstance(ratios, list)
    assert len(ratios) == 10
    assert "1:1" in ratios
    assert "16:9" in ratios


def test_get_aspect_ratio_description():
    """Test aspect ratio description retrieval."""
    desc_1_1 = GeminiService.get_aspect_ratio_description("1:1")
    desc_16_9 = GeminiService.get_aspect_ratio_description("16:9")
    desc_invalid = GeminiService.get_aspect_ratio_description("invalid")
    
    assert "مربع" in desc_1_1 or "Square" in desc_1_1
    assert "افقی" in desc_16_9 or "Landscape" in desc_16_9
    assert "نامشخص" in desc_invalid or desc_invalid == "نامشخص"


def test_validate_image_size(gemini_service):
    """Test image size validation."""
    # Create small test image
    img = Image.new('RGB', (100, 100), color='red')
    img_bytes = BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes = img_bytes.getvalue()
    
    # Should be valid (small image)
    assert gemini_service.validate_image(img_bytes, max_size_mb=10) == True


def test_validate_image_too_large(gemini_service):
    """Test image validation with oversized image."""
    # Create large dummy data (simulating large image)
    large_data = b'0' * (11 * 1024 * 1024)  # 11 MB
    
    # Should be invalid (too large)
    assert gemini_service.validate_image(large_data, max_size_mb=10) == False


def test_validate_image_invalid_format(gemini_service):
    """Test image validation with invalid format."""
    # Invalid image data
    invalid_data = b'not an image'
    
    # Should be invalid
    assert gemini_service.validate_image(invalid_data) == False


def test_save_image(gemini_service, tmp_path):
    """Test saving image to file."""
    # Create test image
    img = Image.new('RGB', (100, 100), color='blue')
    img_bytes = BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes = img_bytes.getvalue()
    
    # Save to temporary file
    output_path = tmp_path / "test_image.png"
    result = gemini_service.save_image(img_bytes, str(output_path))
    
    assert result == True
    assert output_path.exists()


@pytest.mark.asyncio
async def test_generate_text_to_image_mock(gemini_service):
    """Test text-to-image generation with mock."""
    # Mock the client's generate_content method
    with patch.object(gemini_service.client.models, 'generate_content') as mock_generate:
        # Create mock response
        mock_image_data = b'fake_image_data'
        
        mock_part = Mock()
        mock_part.text = None
        mock_part.inline_data = Mock()
        mock_part.inline_data.data = mock_image_data
        
        mock_candidate = Mock()
        mock_candidate.content.parts = [mock_part]
        
        mock_response = Mock()
        mock_response.candidates = [mock_candidate]
        
        mock_generate.return_value = mock_response
        
        # Test generation
        image_bytes, text_response, success = await gemini_service.generate_text_to_image(
            prompt="Test prompt",
            aspect_ratio="1:1"
        )
        
        assert success == True
        assert image_bytes == mock_image_data
        assert text_response is None


@pytest.mark.asyncio
async def test_generate_with_invalid_aspect_ratio(gemini_service):
    """Test generation with invalid aspect ratio."""
    with patch.object(gemini_service.client.models, 'generate_content') as mock_generate:
        mock_image_data = b'fake_image_data'
        
        mock_part = Mock()
        mock_part.text = None
        mock_part.inline_data = Mock()
        mock_part.inline_data.data = mock_image_data
        
        mock_candidate = Mock()
        mock_candidate.content.parts = [mock_part]
        
        mock_response = Mock()
        mock_response.candidates = [mock_candidate]
        
        mock_generate.return_value = mock_response
        
        # Test with invalid aspect ratio (should default to 1:1)
        image_bytes, text_response, success = await gemini_service.generate_text_to_image(
            prompt="Test prompt",
            aspect_ratio="invalid_ratio"
        )
        
        # Should still succeed with default ratio
        assert success == True


@pytest.mark.asyncio
async def test_generate_text_to_image_failure(gemini_service):
    """Test handling of generation failure."""
    with patch.object(gemini_service.client.models, 'generate_content') as mock_generate:
        # Simulate an exception
        mock_generate.side_effect = Exception("API Error")
        
        # Test generation
        image_bytes, text_response, success = await gemini_service.generate_text_to_image(
            prompt="Test prompt"
        )
        
        assert success == False
        assert image_bytes is None
        assert text_response is None


def test_tokens_per_image_constant():
    """Test that TOKENS_PER_IMAGE is set correctly."""
    assert GeminiService.TOKENS_PER_IMAGE == 1290


def test_aspect_ratio_count():
    """Test that we have correct number of aspect ratios."""
    ratios = GeminiService.ASPECT_RATIOS
    assert len(ratios) == 10
