# Contributing to Gemini Image Bot

Thank you for your interest in contributing to Gemini Image Bot! This document provides guidelines and instructions for contributing.

**Project: Gemini Image Bot (Nano Banana)**  
**Author: Amin Davodian (Mohammadamin Davodian)**

---

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:

1. **Clear title** describing the bug
2. **Steps to reproduce** the issue
3. **Expected behavior** vs **actual behavior**
4. **Environment details** (Python version, OS, etc.)
5. **Screenshots** if applicable
6. **Error logs** if available

### Suggesting Features

Feature suggestions are welcome! Please:

1. Check if the feature is already requested
2. Describe the feature in detail
3. Explain why it would be useful
4. Provide example use cases

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/amindavodian/gemini-image-bot.git
   cd gemini-image-bot
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow the code style guidelines
   - Add tests for new features
   - Update documentation

4. **Test your changes**
   ```bash
   pytest tests/ -v
   ```

5. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add feature: description"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request**
   - Provide a clear description
   - Reference related issues
   - Include screenshots if applicable

---

## 📝 Code Style Guidelines

### Python Code Style

Follow **PEP 8** standards:

- Use 4 spaces for indentation (no tabs)
- Maximum line length: 88 characters (Black formatter)
- Use meaningful variable and function names
- Add type hints to all functions
- Write docstrings for all public functions and classes

### Docstring Format

Use Google-style docstrings:

```python
def function_name(param1: str, param2: int) -> bool:
    """
    Brief description of function.
    
    Longer description if needed.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        Description of return value
        
    Raises:
        ValueError: When param1 is invalid
    """
    pass
```

### File Headers

All Python files must include:

```python
"""
Gemini Image Bot - Module Name
Project: Gemini Image Bot (Nano Banana)
Author: Amin Davodian (Mohammadamin Davodian)
Date: YYYY-MM-DD

Brief description of the module.
Developed by Amin Davodian
"""
```

---

## 🏗️ Project Structure

When adding new features:

### Adding a New Handler

1. Create file in `src/bot/handlers/your_handler.py`
2. Define router: `router = Router()`
3. Add handler functions with proper decorators
4. Import and register in `main.py`

### Adding Database Models

1. Add model to `src/database/models.py`
2. Add CRUD operations to `src/database/crud.py`
3. Create database migration if needed

### Adding Keyboards

1. Add keyboard methods to `src/bot/keyboards/user.py` or `admin.py`
2. Use clear, descriptive button text
3. Follow existing naming conventions for callback data

---

## 🧪 Testing

### Writing Tests

- Place tests in `tests/` directory
- Name test files as `test_*.py`
- Use descriptive test function names
- Test both success and failure cases

Example:

```python
import pytest
from src.services import GeminiService

def test_gemini_service_initialization():
    """Test that GeminiService initializes correctly."""
    service = GeminiService(api_key="test_key")
    assert service.api_key == "test_key"
    assert service.model == "gemini-2.5-flash-image"
```

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# Run specific test file
pytest tests/test_services.py

# Run with verbose output
pytest tests/ -v
```

---

## 📚 Documentation

### Updating README

When adding features:
- Update the features list
- Add usage examples
- Update configuration tables
- Add to project status

### Code Comments

- Comment complex logic
- Explain "why" not "what"
- Keep comments up to date
- Use English for all comments

---

## 🔧 Development Setup

### Prerequisites

- Python 3.10+
- Git
- Virtual environment tool

### Setup Steps

1. Clone and enter directory
2. Create virtual environment
3. Install dependencies including dev packages:
   ```bash
   pip install -r requirements.txt
   pip install pytest pytest-cov black flake8 mypy
   ```
4. Copy `.env.example` to `.env` and configure
5. Run tests to verify setup

### Code Quality Tools

```bash
# Format code with Black
black src/ tests/

# Check code style with Flake8
flake8 src/ tests/

# Type checking with MyPy
mypy src/
```

---

## 🚀 Release Process

1. Update version in relevant files
2. Update CHANGELOG.md
3. Run all tests
4. Create git tag: `git tag -a v1.0.0 -m "Release 1.0.0"`
5. Push tag: `git push origin v1.0.0`

---

## 💬 Community Guidelines

### Be Respectful

- Treat everyone with respect
- Be patient with beginners
- Provide constructive feedback
- Celebrate contributions

### Communication

- Use clear, concise language
- Be responsive to feedback
- Ask for help when needed
- Share knowledge

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## 🙏 Thank You

Thank you for contributing to Gemini Image Bot! Your efforts help make this project better for everyone.

**Developed by Amin Davodian (Mohammadamin Davodian)**
