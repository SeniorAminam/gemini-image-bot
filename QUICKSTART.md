# 🚀 Quick Start Guide - Gemini Image Bot

**Project: Gemini Image Bot (Nano Banana)**  
**Author: Amin Davodian (Mohammadamin Davodian)**

Get your bot up and running in 5 minutes!

---

## ⚡ Quick Setup (Windows)

### 1. Prerequisites Check

Make sure you have:
- ✅ Python 3.10+ installed
- ✅ Telegram Bot Token from [@BotFather](https://t.me/botfather)
- ✅ Google Gemini API Key from [Google AI Studio](https://aistudio.google.com/)

### 2. Automated Setup

Open Command Prompt in the project folder and run:

```cmd
setup.bat
```

This will:
- Create virtual environment
- Install all dependencies
- Create `.env` file from template
- Create necessary directories

### 3. Configure Bot

Open `.env` file with Notepad and add your credentials:

```env
BOT_TOKEN=your_telegram_bot_token_here
GEMINI_API_KEY=AIzaSyA_wfcMuBtpg4BkqIXuccRGkHXz5uCTP3I
ADMIN_IDS=your_telegram_user_id
```

**How to get your Telegram User ID:**
1. Send a message to [@userinfobot](https://t.me/userinfobot)
2. Copy your ID number
3. Paste it in `ADMIN_IDS`

### 4. Run Bot

```cmd
run.bat
```

That's it! Your bot is now running! 🎉

---

## ⚡ Quick Setup (Linux/Mac)

### 1. One-Command Setup

```bash
# Clone (if needed)
cd gemini-image-bot

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
```

### 2. Configure

```bash
nano .env
```

Add your credentials and save (Ctrl+O, Enter, Ctrl+X).

### 3. Run

```bash
chmod +x run.sh
./run.sh
```

---

## 🐳 Docker Quick Start

### Using Docker Compose

```bash
# 1. Configure .env first
cp .env.example .env
nano .env

# 2. Build and run
docker-compose up -d

# 3. Check logs
docker-compose logs -f

# 4. Stop
docker-compose down
```

---

## 📱 Testing Your Bot

### First Test

1. Open Telegram
2. Find your bot by username
3. Send `/start`
4. You should see welcome message with menu

### Generate Your First Image

1. Click **🎨 ساخت تصویر** (Generate Image)
2. Select aspect ratio (e.g., 1:1)
3. Send a prompt:
   ```
   A beautiful sunset over mountains
   ```
4. Wait 10-30 seconds
5. Receive your generated image!

### Test Admin Panel

1. Send `/admin` command
2. You should see admin panel (if you added your ID to ADMIN_IDS)
3. Click **📊 آمار کلی** to see bot statistics

---

## 🔧 Troubleshooting

### Bot doesn't start

**Check Python version:**
```bash
python --version  # Should be 3.10+
```

**Reinstall dependencies:**
```bash
pip install --upgrade -r requirements.txt
```

### "Module not found" error

```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

# Then run bot
python main.py
```

### Bot doesn't respond

**Check .env file:**
- Is BOT_TOKEN correct?
- Is GEMINI_API_KEY correct?
- No extra spaces or quotes?

**Check bot with BotFather:**
- Is bot enabled?
- Can you message the bot?

### API errors

**Gemini API:**
- Check API key is valid
- Check you have API quota
- Try generating a simple image first

**Telegram API:**
- Check bot token is correct
- Check internet connection
- Try restarting bot

---

## 📊 Usage Tips

### Good First Prompts

Start with simple prompts:

```
A cute cat
```

Then add details:

```
A cute orange cat sitting on a windowsill, natural lighting
```

Then make it detailed:

```
A photorealistic portrait of a cute orange tabby cat sitting on a 
windowsill, warm natural sunlight from the side, cozy home interior 
in soft focus background, professional pet photography
```

### Aspect Ratios Guide

- **1:1** - Instagram posts, profile pictures
- **16:9** - YouTube thumbnails, presentations  
- **9:16** - Stories, TikTok
- **4:3** - Standard photos

### Rate Limits

By default:
- **50 images per day** per user
- **10 images per hour** per user

Admins can reset limits for users or change defaults in `.env`:
```env
MAX_REQUESTS_PER_DAY=50
MAX_REQUESTS_PER_HOUR=10
```

---

## 📚 Next Steps

Once your bot is running:

1. **Read Full Documentation**
   - [Installation Guide](docs/INSTALLATION.md)
   - [Usage Guide](docs/USAGE.md)
   - [Example Prompts](examples/prompts.md)

2. **Customize Your Bot**
   - Change rate limits in `.env`
   - Add more admins
   - Customize messages in handlers

3. **Deploy to Production**
   - Use Docker for deployment
   - Run on VPS for 24/7 uptime
   - Set up monitoring

4. **Join Community**
   - Star the repo on GitHub
   - Report issues
   - Contribute improvements

---

## 🎯 Common Commands

### User Commands
- `/start` - Start bot and show menu
- `/help` - Display help information
- `/stats` - View your statistics
- `/history` - View generation history
- `/cancel` - Cancel current operation

### Admin Commands
- `/admin` - Access admin panel
- All user commands work for admins too

---

## 💡 Pro Tips

1. **Be Specific:** Detailed prompts = better results
2. **Iterate:** Start simple, add details gradually
3. **Save Good Prompts:** Keep a note of what works
4. **Use Right Ratio:** Choose aspect ratio for your use case
5. **Check History:** Learn from your previous generations

---

## 🆘 Getting Help

### In Bot
- `/help` - Built-in help
- `/support` - Contact information

### Documentation
- Check [README.md](README.md)
- Read [docs/USAGE.md](docs/USAGE.md)
- See [examples/](examples/)

### Community
- GitHub Issues
- Discussions
- Pull Requests welcome!

---

## 🎉 Success Checklist

- ✅ Bot starts without errors
- ✅ Bot responds to `/start`
- ✅ Successfully generated first image
- ✅ Admin panel accessible
- ✅ Statistics showing data
- ✅ History working

If all checked, you're ready to go! 🚀

---

## 📈 What's Next?

### For Users
- Explore different prompts
- Try image editing
- Experiment with aspect ratios
- Build your generation history

### For Developers
- Read the code documentation
- Run tests: `pytest tests/`
- Contribute features
- Report bugs

### For Admins
- Monitor usage statistics
- Manage users if needed
- Adjust rate limits
- Broadcast announcements

---

**Quick Start Guide by Amin Davodian (Mohammadamin Davodian)**

_Need more help? Check the full [README.md](README.md) or create an issue on GitHub!_
