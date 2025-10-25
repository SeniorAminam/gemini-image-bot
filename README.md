# 🎨 Gemini Image Bot (Nano Banana)

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Aiogram](https://img.shields.io/badge/Aiogram-3.13-blue.svg)](https://docs.aiogram.dev/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://github.com/amindavodian/gemini-image-bot/workflows/Python%20Tests/badge.svg)](https://github.com/amindavodian/gemini-image-bot/actions)
[![Docker](https://github.com/amindavodian/gemini-image-bot/workflows/Docker%20Build/badge.svg)](https://github.com/amindavodian/gemini-image-bot/actions)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)
[![GitHub stars](https://img.shields.io/github/stars/amindavodian/gemini-image-bot?style=social)](https://github.com/amindavodian/gemini-image-bot/stargazers)

</div>

**Gemini Image Bot** is a powerful Telegram bot that leverages Google's Gemini 2.5 Flash Image model to generate, edit, and compose images using AI. Built with Python and Aiogram 3.

> 🌟 **Developed by [Amin Davodian](https://github.com/amindavodian) (Mohammadamin Davodian)**

---

## ✨ Features

### 🎨 Image Generation Capabilities
- **Text-to-Image**: Generate high-quality images from text descriptions
- **Image Editing**: Modify existing images with text prompts (add/remove elements, change styles, adjust colors)
- **Multi-Image Composition**: Combine multiple images into one
- **Multiple Aspect Ratios**: Support for 10 different aspect ratios (1:1, 16:9, 9:16, 4:3, 3:4, etc.)
- **High-Fidelity Text Rendering**: Generate images with legible text for logos and posters

### 🔐 User Management
- User registration and authentication
- Generation history tracking
- Personal statistics (success rate, tokens used, avg generation time)
- Daily usage limits (configurable)
- Hourly rate limiting to prevent spam

### 👑 Admin Panel
- Global bot statistics
- User management (ban/unban, search)
- Reset user limits
- Broadcast messages to all users
- Admin action logs
- System settings configuration

### 📊 Analytics & Logging
- Detailed generation history for each user
- Success/failure tracking
- Token consumption monitoring
- Admin activity logs
- Comprehensive system logging with Loguru

### 🗄️ Database
- Async SQLAlchemy with SQLite (easily switchable to PostgreSQL/MySQL)
- Efficient data models for users, generations, stats, and logs
- Automatic database migrations support

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- Google Gemini API Key (from [Google AI Studio](https://aistudio.google.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/amindavodian/gemini-image-bot.git
   cd gemini-image-bot
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your credentials:
   ```env
   BOT_TOKEN=your_telegram_bot_token
   GEMINI_API_KEY=your_gemini_api_key
   ADMIN_IDS=your_telegram_user_id
   ```

5. **Run the bot**
   ```bash
   python main.py
   ```

---

## 📖 Usage

### User Commands

- `/start` - Start the bot and see main menu
- `/help` - Display help and usage guide
- `/stats` - View your personal statistics
- `/history` - View your generation history
- `/support` - Get support information
- `/cancel` - Cancel current operation

### Admin Commands

- `/admin` - Access admin panel (admin only)

### Menu Options

**🎨 Generate Image** - Create images from text descriptions  
**📝 Edit Image** - Modify existing images  
**📊 My Stats** - View your usage statistics  
**📜 History** - Browse your generation history  
**ℹ️ Help** - Get usage instructions  
**⚙️ Settings** - Configure your preferences

---

## 🏗️ Project Structure

```
gemini-image-bot/
├── main.py                     # Main entry point
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── LICENSE                    # MIT License
│
├── src/
│   ├── bot/
│   │   ├── handlers/          # Message and command handlers
│   │   │   ├── start.py       # Start and basic commands
│   │   │   ├── image_generation.py  # Image generation logic
│   │   │   ├── history.py     # History viewing
│   │   │   └── admin.py       # Admin panel
│   │   ├── keyboards/         # Reply and inline keyboards
│   │   │   ├── user.py        # User keyboards
│   │   │   └── admin.py       # Admin keyboards
│   │   └── middleware/        # Middleware components
│   │       └── rate_limit.py  # Rate limiting
│   │
│   ├── database/              # Database layer
│   │   ├── models.py          # SQLAlchemy models
│   │   └── crud.py            # Database operations
│   │
│   ├── services/              # External services
│   │   └── gemini_service.py  # Gemini API integration
│   │
│   └── utils/                 # Utilities
│       ├── config.py          # Configuration management
│       └── logger.py          # Logging setup
│
├── docs/                      # Documentation
├── examples/                  # Example prompts and usage
└── tests/                     # Unit tests
```

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `BOT_TOKEN` | Telegram Bot API Token | *Required* |
| `GEMINI_API_KEY` | Google Gemini API Key | *Required* |
| `ADMIN_IDS` | Comma-separated admin user IDs | "" |
| `DATABASE_URL` | Database connection URL | `sqlite+aiosqlite:///./gemini_bot.db` |
| `MAX_REQUESTS_PER_DAY` | Daily request limit per user | 50 |
| `MAX_REQUESTS_PER_HOUR` | Hourly request limit per user | 10 |
| `DEFAULT_ASPECT_RATIO` | Default image aspect ratio | 1:1 |
| `LOG_LEVEL` | Logging level (INFO/DEBUG/WARNING) | INFO |

### Aspect Ratios

| Ratio | Resolution | Description |
|-------|------------|-------------|
| 1:1 | 1024×1024 | Square |
| 16:9 | 1344×768 | Widescreen landscape |
| 9:16 | 768×1344 | Portrait (Stories) |
| 4:3 | 1184×864 | Standard landscape |
| 3:4 | 864×1184 | Standard portrait |
| 21:9 | 1536×672 | Cinematic |

---

## 🎯 Prompting Tips

### Text-to-Image Best Practices

1. **Be Descriptive**: Use detailed, narrative descriptions
   ```
   A photorealistic close-up of a nano banana dish in a fancy restaurant,
   illuminated by warm candlelight, with elegant table setting in the background
   ```

2. **Photography Terms**: Mention camera angles, lens types, lighting
   ```
   A wide-angle shot of a modern living room, captured with soft natural lighting
   from large windows, emphasizing the minimalist design
   ```

3. **Artistic Style**: Specify the art style or medium
   ```
   A watercolor painting of a sunset over mountains, with vibrant orange and
   purple hues blending softly
   ```

### Image Editing

- **Adding Elements**: "Add a red hat to the person in the image"
- **Removing Elements**: "Remove the background and replace with a beach scene"
- **Style Transfer**: "Transform this photo into an oil painting style"
- **Color Grading**: "Make the colors warmer and increase contrast"

---

## 🗃️ Database Schema

### Users Table
- `user_id` - Telegram user ID (primary key)
- `username` - Telegram username
- `first_name`, `last_name` - User names
- `is_admin`, `is_banned` - Status flags
- `total_generations`, `daily_generations` - Counters
- `joined_at`, `last_active` - Timestamps

### Generation History Table
- `id` - Auto-increment ID
- `user_id` - Foreign key to users
- `prompt` - Generation prompt
- `aspect_ratio` - Image aspect ratio
- `generation_mode` - Type (text-to-image, edit, compose)
- `success` - Success flag
- `tokens_used` - Token consumption
- `created_at` - Timestamp

### User Stats Table
- Per-user detailed statistics
- Success/failure counts
- Average generation time
- Total tokens used

### Admin Logs Table
- Admin action tracking
- Audit trail for administrative operations

---

## 🧪 Testing

Run tests with pytest:

```bash
pytest tests/ -v
```

With coverage:

```bash
pytest tests/ --cov=src --cov-report=html
```

---

## 🛠️ Development

### Adding New Features

1. Create new handler in `src/bot/handlers/`
2. Add keyboard layouts in `src/bot/keyboards/`
3. Update database models if needed in `src/database/models.py`
4. Register handler in `main.py`

### Database Migrations

Using Alembic for migrations:

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head
```

---

## 📝 API Reference

### Gemini API

This bot uses **Gemini 2.5 Flash Image** model:
- Model: `gemini-2.5-flash-image`
- Tokens per image: 1290 (flat rate up to 1024×1024px)
- All generated images include SynthID watermark

[Official Documentation](https://ai.google.dev/gemini-api/docs/image-generation)

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Style

- Follow PEP8 for Python code
- Use type hints
- Write docstrings for all functions
- Add unit tests for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Amin Davodian (Mohammadamin Davodian)**

- GitHub: [@amindavodian](https://github.com/amindavodian)
- Email: [your-email@example.com]

---

## 🙏 Acknowledgments

- [Google Gemini API](https://ai.google.dev/) - AI image generation
- [Aiogram](https://docs.aiogram.dev/) - Telegram Bot framework
- [SQLAlchemy](https://www.sqlalchemy.org/) - Database ORM
- [Loguru](https://github.com/Delgan/loguru) - Logging library

---

## 📊 Project Status

- ✅ Core image generation
- ✅ User management
- ✅ Admin panel
- ✅ Rate limiting
- ✅ History tracking
- ✅ Statistics
- 🔄 Multi-turn editing
- 🔄 Advanced prompting
- 📋 Video generation (future)

---

## 🐛 Bug Reports

Found a bug? Please open an issue with:
- Description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Screenshots if applicable

---

## ⭐ Show Your Support

If you find this project useful, please consider giving it a star on GitHub!

---

**Made with ❤️ by Amin Davodian**
