# 🚀 راهنمای آپلود به GitHub

**پروژه:** Gemini Image Bot (Nano Banana)  
**توسعه‌دهنده:** امین داودیان (محمدامین داودیان)

این راهنما گام‌به‌گام نحوه آپلود پروژه به GitHub را توضیح می‌دهد.

---

## 📋 پیش‌نیازها

قبل از شروع، اطمینان حاصل کنید:

- ✅ Git نصب شده است (`git --version`)
- ✅ حساب GitHub دارید
- ✅ Git config تنظیم شده:
  ```bash
  git config --global user.name "Amin Davodian"
  git config --global user.email "your-email@example.com"
  ```

---

## 🎯 مرحله 1: ایجاد Repository در GitHub

### روی وب‌سایت GitHub:

1. به [GitHub.com](https://github.com) بروید
2. روی **+** (گوشه بالا سمت راست) کلیک کنید
3. **New repository** را انتخاب کنید
4. مشخصات را وارد کنید:
   - **Repository name:** `gemini-image-bot`
   - **Description:** `A powerful Telegram bot for AI-powered image generation using Google Gemini 2.5 Flash Image`
   - **Visibility:** Public (یا Private)
   - ❌ **DON'T** initialize with README, .gitignore, or license (ما خودمان داریم)
5. **Create repository** را بزنید

---

## 🔧 مرحله 2: آماده‌سازی محلی

در پوشه پروژه، terminal را باز کنید:

```bash
cd D:\Amin\Projects\Programming\Telegram\Bots\Tests\gemini-image-bot
```

### بررسی فایل‌های موجود:

```bash
# مشاهده لیست فایل‌ها
ls -la

# بررسی .gitignore
cat .gitignore

# اطمینان از عدم وجود .env
ls -la | grep .env
```

**⚠️ مهم:** اطمینان حاصل کنید فایل `.env` وجود **ندارد** یا در `.gitignore` است!

---

## 📦 مرحله 3: Initialize Git Repository

```bash
# Initialize git
git init

# بررسی وضعیت
git status
```

### خروجی مورد انتظار:
```
On branch main
No commits yet
Untracked files:
  .env.example
  .gitignore
  README.md
  main.py
  ...
```

---

## ✅ مرحله 4: افزودن فایل‌ها به Git

```bash
# افزودن تمام فایل‌ها (به جز موارد .gitignore)
git add .

# بررسی فایل‌های آماده commit
git status
```

### بررسی که این فایل‌ها **نباید** add شوند:
- ❌ `.env`
- ❌ `*.db`
- ❌ `*.pyc`
- ❌ `__pycache__/`
- ❌ `venv/`

اگر اضافه شده‌اند، حذف کنید:
```bash
git rm --cached .env
git rm -r --cached venv/
git rm -r --cached __pycache__/
```

---

## 💾 مرحله 5: اولین Commit

```bash
# اولین commit
git commit -m "🎉 Initial commit: Gemini Image Bot v1.0.0

- Complete bot implementation with Aiogram 3
- Text-to-image, image editing, multi-image composition
- Admin panel with user management
- Rate limiting and statistics
- Comprehensive documentation in English and Persian
- Docker support
- Unit tests
- GitHub Actions CI/CD

Developed by Amin Davodian (Mohammadamin Davodian)"
```

---

## 🔗 مرحله 6: اتصال به GitHub

```bash
# افزودن remote (آدرس repository خود را جایگزین کنید)
git remote add origin https://github.com/amindavodian/gemini-image-bot.git

# بررسی remote
git remote -v
```

### خروجی مورد انتظار:
```
origin  https://github.com/amindavodian/gemini-image-bot.git (fetch)
origin  https://github.com/amindavodian/gemini-image-bot.git (push)
```

---

## 🚀 مرحله 7: Push به GitHub

```bash
# تغییر نام branch اصلی به main (اگر master است)
git branch -M main

# Push به GitHub
git push -u origin main
```

**اگر خطای authentication گرفتید:**

### استفاده از Personal Access Token:

1. به [GitHub Settings → Developer settings → Personal access tokens](https://github.com/settings/tokens) بروید
2. **Generate new token (classic)** را بزنید
3. دسترسی‌های لازم را انتخاب کنید: `repo`, `workflow`
4. Token را کپی کنید
5. هنگام push، به جای password از token استفاده کنید

یا از Git Credential Manager استفاده کنید:

```bash
# ویندوز
git credential-manager install

# لینوکس/Mac
git config --global credential.helper store
```

---

## 🎨 مرحله 8: بهینه‌سازی README

README را در GitHub مشاهده کنید و اطمینان حاصل کنید:

- ✅ Badges نمایش داده می‌شوند
- ✅ عکس‌ها (اگر هست) load می‌شوند
- ✅ لینک‌ها کار می‌کنند
- ✅ Syntax highlighting فعال است

---

## 🏷️ مرحله 9: ایجاد Release

### روی GitHub:

1. به تب **Releases** بروید
2. **Create a new release** را بزنید
3. مشخصات را وارد کنید:
   - **Tag version:** `v1.0.0`
   - **Release title:** `v1.0.0 - Initial Release`
   - **Description:** از CHANGELOG.md کپی کنید
4. **Publish release** را بزنید

### از Command Line:

```bash
# ایجاد tag
git tag -a v1.0.0 -m "Release v1.0.0 - Initial Release"

# Push tag
git push origin v1.0.0
```

---

## ⚙️ مرحله 10: فعال‌سازی GitHub Features

### GitHub Actions:

1. به تب **Actions** بروید
2. Workflows باید خودکار فعال شوند
3. بررسی کنید که testها می‌گذرند

### Issues:

1. به **Settings → Features** بروید
2. ✅ Issues را فعال کنید
3. ✅ Wiki را فعال کنید (اختیاری)
4. ✅ Discussions را فعال کنید

### Pages (اختیاری):

1. به **Settings → Pages** بروید
2. Source را انتخاب کنید
3. ✅ Deploy from branch: `main` → `/docs`

---

## 📊 مرحله 11: افزودن Topics

روی صفحه اصلی repository:

1. روی ⚙️ (کنار About) کلیک کنید
2. Topics را اضافه کنید:
   ```
   telegram-bot
   image-generation
   ai
   gemini-api
   python
   aiogram
   machine-learning
   computer-vision
   persian
   open-source
   ```

---

## 🎯 مرحله 12: Badges واقعی

README را ویرایش کنید و badge‌های زیر را بروزرسانی کنید:

```markdown
[![Tests](https://github.com/USERNAME/REPO/workflows/Python%20Tests/badge.svg)](https://github.com/USERNAME/REPO/actions)
[![Docker](https://github.com/USERNAME/REPO/workflows/Docker%20Build/badge.svg)](https://github.com/USERNAME/REPO/actions)
[![GitHub stars](https://img.shields.io/github/stars/USERNAME/REPO?style=social)](https://github.com/USERNAME/REPO/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/USERNAME/REPO?style=social)](https://github.com/USERNAME/REPO/network/members)
[![GitHub issues](https://img.shields.io/github/issues/USERNAME/REPO)](https://github.com/USERNAME/REPO/issues)
[![GitHub license](https://img.shields.io/github/license/USERNAME/REPO)](https://github.com/USERNAME/REPO/blob/main/LICENSE)
```

---

## 🔄 Workflow بعدی

### برای تغییرات جدید:

```bash
# بررسی وضعیت
git status

# افزودن تغییرات
git add .

# Commit
git commit -m "✨ Add new feature: description"

# Push
git push origin main
```

### Branch‌بندی:

```bash
# ایجاد branch جدید
git checkout -b feature/new-feature

# توسعه...

# Commit و push
git add .
git commit -m "Feature: description"
git push origin feature/new-feature

# در GitHub, create Pull Request
```

---

## 📝 Commit Message Convention

از این فرمت استفاده کنید:

```
<type>: <subject>

<body (optional)>

<footer (optional)>
```

**Types:**
- ✨ `feat` - ویژگی جدید
- 🐛 `fix` - رفع باگ
- 📝 `docs` - تغییرات مستندات
- 💄 `style` - فرمت‌بندی کد
- ♻️ `refactor` - بازنویسی کد
- ⚡ `perf` - بهبود عملکرد
- ✅ `test` - افزودن تست
- 🔧 `chore` - تغییرات build/config

**مثال:**
```bash
git commit -m "✨ feat: Add multi-language support

- Add English and Persian translations
- Update UI for language selection
- Add language switcher in settings

Closes #42"
```

---

## 🛡️ Security Checks

قبل از push، همیشه:

```bash
# چک کنید .env در git نیست
git ls-files | grep .env

# بررسی secrets در کد
git diff --cached

# اجرای تست‌ها
pytest tests/

# بررسی لینتر
flake8 src/
```

---

## 📚 منابع مفید

- [GitHub Docs](https://docs.github.com/)
- [Git Book](https://git-scm.com/book/en/v2)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Semantic Versioning](https://semver.org/)

---

## ✅ چک‌لیست نهایی

قبل از انتشار، اطمینان حاصل کنید:

- [ ] `.env` در `.gitignore` است و push نشده
- [ ] تمام APIkeys/secrets حذف شده‌اند
- [ ] README کامل و واضح است
- [ ] LICENSE موجود است
- [ ] تست‌ها می‌گذرند
- [ ] GitHub Actions کار می‌کند
- [ ] Badges بروز هستند
- [ ] Release ایجاد شده
- [ ] Topics اضافه شده
- [ ] مستندات کامل است

---

## 🎉 تبریک!

پروژه شما حالا روی GitHub منتشر شده است! 🚀

### مراحل بعدی:

1. ✅ به دوستان و همکاران خود معرفی کنید
2. ⭐ از دیگران بخواهید Star بدهند
3. 🐛 Issues را پاسخ دهید
4. 🔄 Pull Requestها را بررسی کنید
5. 📊 آمار repository را دنبال کنید
6. 📢 در شبکه‌های اجتماعی share کنید

---

## 💬 کمک بیشتر

اگر مشکلی داشتید:

- 📖 [GitHub Guides](https://guides.github.com/)
- 💬 [GitHub Community](https://github.community/)
- 📧 ایمیل: your-email@example.com

---

**توسعه داده شده توسط امین داودیان (محمدامین داودیان)**

موفق باشید! 🎊
