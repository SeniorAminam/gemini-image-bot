# 📦 Installation Guide - Gemini Image Bot

**Project: Gemini Image Bot (Nano Banana)**  
**Author: Amin Davodian (Mohammadamin Davodian)**

Complete installation guide for Windows, Linux, and macOS.

---

## 📋 Prerequisites

### Required Software

1. **Python 3.10 or higher**
   - Download from [python.org](https://www.python.org/downloads/)
   - Verify installation: `python --version`

2. **Git** (optional but recommended)
   - Download from [git-scm.com](https://git-scm.com/)
   - Verify installation: `git --version`

3. **Telegram Bot Token**
   - Create a bot with [@BotFather](https://t.me/botfather)
   - Send `/newbot` and follow instructions
   - Save your bot token securely

4. **Google Gemini API Key**
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Create a new API key
   - Copy and save the key

---

## 🪟 Windows Installation

### Step 1: Download Project

**Option A: Using Git**
```cmd
git clone https://github.com/amindavodian/gemini-image-bot.git
cd gemini-image-bot
```

**Option B: Manual Download**
1. Download ZIP from GitHub
2. Extract to desired location
3. Open Command Prompt in that folder

### Step 2: Create Virtual Environment

```cmd
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```cmd
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure Environment

```cmd
copy .env.example .env
notepad .env
```

Edit `.env` with your credentials:
```env
BOT_TOKEN=123456789:ABCdefGHIjklMNOpqrsTUVwxyz
GEMINI_API_KEY=AIzaSyA_wfcMuBtpg4BkqIXuccRGkHXz5uCTP3I
ADMIN_IDS=123456789
```

### Step 5: Run Bot

```cmd
python main.py
```

---

## 🐧 Linux Installation

### Step 1: Update System

```bash
sudo apt update
sudo apt upgrade -y
```

### Step 2: Install Python (if not installed)

```bash
sudo apt install python3.10 python3.10-venv python3-pip -y
```

### Step 3: Clone Project

```bash
git clone https://github.com/amindavodian/gemini-image-bot.git
cd gemini-image-bot
```

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Configure Environment

```bash
cp .env.example .env
nano .env
```

Add your credentials and save (Ctrl+O, Enter, Ctrl+X).

### Step 7: Run Bot

```bash
python main.py
```

### Step 8: Run as Service (Optional)

Create systemd service:

```bash
sudo nano /etc/systemd/system/gemini-bot.service
```

Add configuration:
```ini
[Unit]
Description=Gemini Image Bot
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/path/to/gemini-image-bot
Environment="PATH=/path/to/gemini-image-bot/venv/bin"
ExecStart=/path/to/gemini-image-bot/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable gemini-bot
sudo systemctl start gemini-bot
sudo systemctl status gemini-bot
```

---

## 🍎 macOS Installation

### Step 1: Install Homebrew (if not installed)

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### Step 2: Install Python

```bash
brew install python@3.10
```

### Step 3: Clone Project

```bash
git clone https://github.com/amindavodian/gemini-image-bot.git
cd gemini-image-bot
```

### Step 4: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Configure Environment

```bash
cp .env.example .env
nano .env
```

### Step 7: Run Bot

```bash
python main.py
```

---

## 🐳 Docker Installation

### Using Docker Compose

1. **Create Dockerfile** (already included):

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
```

2. **Create docker-compose.yml**:

```yaml
version: '3.8'

services:
  gemini-bot:
    build: .
    env_file:
      - .env
    volumes:
      - ./logs:/app/logs
      - ./gemini_bot.db:/app/gemini_bot.db
    restart: unless-stopped
```

3. **Run**:

```bash
docker-compose up -d
```

---

## ☁️ VPS Deployment

### Recommended VPS Providers

- DigitalOcean (recommended)
- Linode
- Vultr
- AWS Lightsail

### Quick VPS Setup

1. **Connect to VPS**:
   ```bash
   ssh root@your_vps_ip
   ```

2. **Install Dependencies**:
   ```bash
   apt update && apt upgrade -y
   apt install python3.10 python3-pip git -y
   ```

3. **Clone and Setup**:
   ```bash
   cd /opt
   git clone https://github.com/amindavodian/gemini-image-bot.git
   cd gemini-image-bot
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configure**:
   ```bash
   cp .env.example .env
   nano .env
   ```

5. **Create Service** (see Linux Step 8 above)

6. **Setup Firewall**:
   ```bash
   ufw allow ssh
   ufw enable
   ```

---

## 🔧 Troubleshooting

### Common Issues

**1. Module Not Found Error**
```bash
pip install --upgrade -r requirements.txt
```

**2. Permission Denied (Linux/Mac)**
```bash
chmod +x main.py
```

**3. Port Already in Use**
- Check if bot is already running
- Kill existing process:
  ```bash
  ps aux | grep python
  kill -9 <process_id>
  ```

**4. Database Locked**
```bash
# Remove database file and restart
rm gemini_bot.db
python main.py
```

**5. SSL Certificate Error**
```bash
pip install --upgrade certifi
```

---

## 📊 Verifying Installation

After starting the bot, verify:

1. ✅ Bot responds to `/start` command
2. ✅ Logs appear in console
3. ✅ Database file created (`gemini_bot.db`)
4. ✅ Bot shows as online in Telegram

Test commands:
- `/start` - Should show welcome message
- `/help` - Should display help
- `/stats` - Should show your statistics

---

## 🔄 Updating

### Manual Update

```bash
cd gemini-image-bot
git pull
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install --upgrade -r requirements.txt
python main.py
```

### With systemd service

```bash
cd gemini-image-bot
git pull
source venv/bin/activate
pip install --upgrade -r requirements.txt
sudo systemctl restart gemini-bot
```

---

## 📝 Next Steps

After installation:

1. Test basic functionality
2. Add yourself as admin in `.env`
3. Configure rate limits if needed
4. Set up backup for database
5. Monitor logs regularly
6. Read [Usage Guide](USAGE.md)

---

## 💡 Tips

- **Backup regularly**: Your database contains all user data
- **Monitor logs**: Check for errors and issues
- **Update dependencies**: Keep packages up to date
- **Secure your keys**: Never commit `.env` to git
- **Use HTTPS**: When deploying webhooks

---

## 🆘 Getting Help

If you encounter issues:

1. Check [Troubleshooting](#troubleshooting) section
2. Search existing GitHub issues
3. Create new issue with details
4. Join our community chat

---

**Installation guide by Amin Davodian (Mohammadamin Davodian)**
