# 🚀 شروع سریع - ربات تولید تصویر Gemini

**پروژه:** ربات تصویر Gemini (نانو بانانا)  
**سازنده:** امین داودیان (محمدامین داودیان)

---

## ✅ قبل از شروع

این موارد را آماده کنید:
1. ✅ Python 3.10 یا بالاتر نصب باشد
2. ✅ توکن ربات تلگرام از [@BotFather](https://t.me/botfather)
3. ✅ کلید API گوگل Gemini از [Google AI Studio](https://aistudio.google.com/)
4. ✅ شناسه تلگرام خود (از [@userinfobot](https://t.me/userinfobot))

---

## 🪟 ویندوز - 3 مرحله ساده

### مرحله 1: نصب خودکار
```cmd
setup.bat
```
این دستور:
- محیط مجازی می‌سازد
- تمام پکیج‌ها را نصب می‌کند
- فایل `.env` را ایجاد می‌کند

### مرحله 2: تنظیم
فایل `.env` را با Notepad باز کنید:
```cmd
notepad .env
```

این اطلاعات را وارد کنید:
```env
BOT_TOKEN=123456:ABCdef...         # از BotFather
GEMINI_API_KEY=AIzaSyA_...         # از Google AI Studio
ADMIN_IDS=123456789                # شناسه تلگرام شما
```

### مرحله 3: اجرا
```cmd
run.bat
```

**تمام! ربات شما آماده است! 🎉**

---

## 🐧 لینوکس / Mac

### مرحله 1: نصب
```bash
# ساخت محیط مجازی
python3 -m venv venv
source venv/bin/activate

# نصب وابستگی‌ها
pip install -r requirements.txt

# ایجاد فایل تنظیمات
cp .env.example .env
```

### مرحله 2: تنظیم
```bash
nano .env
```

اطلاعات خود را وارد کنید و ذخیره کنید (Ctrl+O, Enter, Ctrl+X)

### مرحله 3: اجرا
```bash
chmod +x run.sh
./run.sh
```

---

## 🐳 استفاده از Docker

```bash
# 1. تنظیم
cp .env.example .env
nano .env

# 2. اجرا
docker-compose up -d

# 3. مشاهده لاگ‌ها
docker-compose logs -f

# 4. توقف
docker-compose down
```

---

## 📱 تست اولیه ربات

### گام 1: باز کردن ربات
1. تلگرام را باز کنید
2. ربات خود را با نام کاربری پیدا کنید
3. دکمه Start را بزنید

### گام 2: تولید اولین تصویر
1. روی **🎨 ساخت تصویر** کلیک کنید
2. نسبت تصویر را انتخاب کنید (مثلاً 1:1)
3. یک توضیح بنویسید:
   ```
   یک گربه بامزه با کلاه قرمز
   ```
4. صبر کنید (10-30 ثانیه)
5. تصویر شما آماده است! 🎨

### گام 3: تست پنل ادمین
1. دستور `/admin` را بفرستید
2. باید پنل مدیریت را ببینید
3. روی **📊 آمار کلی** کلیک کنید

---

## 💡 نمونه پرامپت‌ها

### ساده
```
یک فنجان قهوه روی میز
```

### بهتر
```
یک فنجان قهوه با لته آرت، روی میز چوبی، نور صبحگاهی
```

### حرفه‌ای
```
A professional photo of a latte with beautiful latte art, on a 
rustic wooden table, soft morning sunlight from the window, 
shallow depth of field, cozy cafe atmosphere, high quality
```

---

## 🎯 دستورات مهم

### کاربر عادی
- `/start` - شروع ربات
- `/help` - راهنما
- `/stats` - آمار من
- `/history` - تاریخچه
- `/cancel` - لغو

### ادمین
- `/admin` - پنل مدیریت

---

## ⚙️ تنظیمات مهم

در فایل `.env`:

```env
# محدودیت روزانه (تعداد تصویر در روز)
MAX_REQUESTS_PER_DAY=50

# محدودیت ساعتی (تعداد تصویر در ساعت)
MAX_REQUESTS_PER_HOUR=10

# نسبت پیش‌فرض
DEFAULT_ASPECT_RATIO=1:1

# سطح لاگ (INFO, DEBUG, ERROR)
LOG_LEVEL=INFO
```

---

## 🔧 مشکلات متداول

### ربات اجرا نمی‌شود

**چک کنید:**
```bash
# نسخه پایتون
python --version

# آیا در محیط مجازی هستید؟
# ویندوز:
venv\Scripts\activate

# لینوکس/Mac:
source venv/bin/activate
```

**دوباره نصب:**
```bash
pip install --upgrade -r requirements.txt
```

### ربات جواب نمی‌دهد

**بررسی کنید:**
- آیا `BOT_TOKEN` درست است؟
- آیا `GEMINI_API_KEY` معتبر است؟
- آیا در فایل `.env` فاصله اضافی یا گیومه وجود دارد؟

**با BotFather چک کنید:**
1. به [@BotFather](https://t.me/botfather) بروید
2. دستور `/mybots` را بفرستید
3. ربات خود را انتخاب کنید
4. از فعال بودن آن اطمینان حاصل کنید

### خطای API

**Gemini API:**
- کلید API را چک کنید
- اطمینان حاصل کنید سهمیه (quota) دارید
- ابتدا یک تصویر ساده تولید کنید

### خطای Module Not Found

```bash
# فعال کردن محیط مجازی
venv\Scripts\activate   # ویندوز
source venv/bin/activate  # لینوکس/Mac

# نصب مجدد
pip install -r requirements.txt
```

---

## 📊 بررسی نصب موفق

پس از اجرا، این موارد را چک کنید:

- ✅ ربات به `/start` جواب می‌دهد
- ✅ لاگ‌ها در کنسول نمایش داده می‌شوند
- ✅ فایل `gemini_bot.db` ایجاد شده
- ✅ ربات در تلگرام آنلاین است
- ✅ می‌توان تصویر تولید کرد
- ✅ پنل ادمین کار می‌کند

---

## 📚 مستندات بیشتر

### مستندات فارسی
- 📋 [خلاصه کامل پروژه](PROJECT_SUMMARY_FA.md)
- 📖 [README فارسی](README_FA.md)

### مستندات انگلیسی
- 📦 [نصب کامل](docs/INSTALLATION.md)
- 📖 [راهنمای استفاده](docs/USAGE.md)
- 💡 [نمونه پرامپت‌ها](examples/prompts.md)
- 🔄 [فلوهای کاری](examples/workflows.md)

---

## 🎨 نسبت‌های تصویر

| نسبت | رزولوشن | کاربرد |
|------|---------|--------|
| 1:1 | 1024×1024 | پست اینستاگرام |
| 16:9 | 1344×768 | یوتیوب، ارائه |
| 9:16 | 768×1344 | استوری، تیک‌تاک |
| 4:3 | 1184×864 | عکس استاندارد |
| 3:4 | 864×1184 | پرتره |
| 21:9 | 1536×672 | سینمایی |

---

## 🔒 نکات امنیتی

1. **هرگز فایل `.env` را commit نکنید**
2. **توکن‌ها را با کسی share نکنید**
3. **به روز رسانی منظم** داشته باشید
4. **backup از دیتابیس** بگیرید
5. **لاگ‌ها را چک** کنید

---

## 💰 هزینه استفاده

### Gemini API
- **رایگان:** تا حد معقول
- **هر تصویر:** 1290 توکن
- **قیمت:** بر اساس استفاده (pricing گوگل را ببینید)

### Telegram API
- **کاملاً رایگان** ✅

---

## 🚀 استقرار در سرور

### VPS ساده
```bash
# 1. اتصال به سرور
ssh root@your_server_ip

# 2. کلون پروژه
git clone https://github.com/your-repo/gemini-image-bot.git
cd gemini-image-bot

# 3. نصب و تنظیم
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
nano .env

# 4. اجرا با systemd (اختیاری)
# فایل service ایجاد کنید و enable کنید
```

### با Docker (توصیه می‌شود)
```bash
# در سرور
git clone https://github.com/your-repo/gemini-image-bot.git
cd gemini-image-bot
cp .env.example .env
nano .env
docker-compose up -d
```

---

## 📈 نظارت

### مشاهده لاگ‌ها
```bash
# مستقیم
tail -f logs/bot.log

# با Docker
docker-compose logs -f
```

### چک کردن وضعیت
```bash
# سیستمی
systemctl status gemini-bot

# Docker
docker-compose ps
```

---

## 🎯 چک‌لیست موفقیت

بعد از نصب و اجرا:

- [x] ربات بدون خطا اجرا می‌شود
- [x] ربات به `/start` پاسخ می‌دهد
- [x] اولین تصویر با موفقیت تولید شد
- [x] پنل ادمین قابل دسترسی است
- [x] آمار نمایش داده می‌شود
- [x] تاریخچه کار می‌کند
- [x] دیتابیس ذخیره می‌شود

**اگر همه چک شدند، شما آماده‌اید! 🎉**

---

## 🆘 کمک بیشتر نیاز دارید؟

### داخل ربات
- `/help` - راهنمای داخلی
- `/support` - اطلاعات تماس

### GitHub
- [Issues](https://github.com/amindavodian/gemini-image-bot/issues)
- [Discussions](https://github.com/amindavodian/gemini-image-bot/discussions)

---

## 🎉 مراحل بعدی

### برای کاربران
1. پرامپت‌های مختلف را امتحان کنید
2. ویرایش تصویر را تست کنید
3. نسبت‌های مختلف را امتحان کنید
4. تاریخچه خود را بسازید

### برای توسعه‌دهندگان
1. کد را بخوانید و بفهمید
2. تست‌ها را اجرا کنید: `pytest tests/`
3. ویژگی‌های جدید اضافه کنید
4. باگ‌ها را گزارش دهید

### برای ادمین‌ها
1. آمار استفاده را نظارت کنید
2. کاربران را در صورت نیاز مدیریت کنید
3. محدودیت‌ها را تنظیم کنید
4. اطلاعیه‌ها را broadcast کنید

---

**آیا سوالی دارید؟**

✉️ ایمیل: your-email@example.com  
🐙 GitHub: [@amindavodian](https://github.com/amindavodian)  
💬 تلگرام: @YourTelegram

---

**ساخته شده با ❤️ توسط امین داودیان (محمدامین داودیان)**

_موفق باشید! 🚀_
