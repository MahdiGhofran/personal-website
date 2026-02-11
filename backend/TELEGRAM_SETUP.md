# 📱 Telegram Notification Setup Guide

Get notified on Telegram whenever someone sends you a message!

## 🚀 Quick Setup (5 minutes)

### Step 1: Create a Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot`
3. Choose a name: `Mahdi Ghofran Website`
4. Choose a username: `mahdi_ghofran_website_bot`
5. **Copy the API token** (looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`)

### Step 2: Get Your Chat ID

1. Search for `@userinfobot` on Telegram
2. Send `/start`
3. **Copy your ID number** (e.g., `123456789`)

### Step 3: Configure the Backend

Edit `backend/main.py` and update these lines (around line 50):

```python
# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN = "1234567890:ABCdefGHIjklMNOpqrsTUVwxyz"  # Your token
TELEGRAM_CHAT_ID = "123456789"  # Your chat ID
```

### Step 4: Restart Backend

```bash
# Stop current server (Ctrl+C)
# Restart
python main.py
```

### Step 5: Test It!

1. Go to your website contact form
2. Send a test message
3. Check Telegram - you should receive a notification! 🎉

---

## 📬 What You'll Receive

When someone sends a message, you'll get:

```
📬 New Contact Message!

👤 From: John Doe
📧 Email: john@example.com
📝 Subject: Project Inquiry

💬 Message:
Hello, I'd like to discuss a project...

🕐 2024-11-25 14:30
```

When you publish a blog post:

```
📝 New Blog Post Published!

📰 Title: Getting Started with Docker
📂 Category: DevOps
🏷 Tags: docker, containers, devops
⏱ Read time: 5 min

🔗 View Post
```

---

## 🔧 Troubleshooting

### Not receiving notifications?

1. **Check bot token** - Make sure it's correct
2. **Check chat ID** - Must be your personal chat ID
3. **Start the bot** - Open your bot in Telegram and click "Start"
4. **Check logs** - Look for errors in terminal

### Test with curl:

```bash
curl -X POST "https://api.telegram.org/bot<YOUR_TOKEN>/sendMessage" \
     -d "chat_id=<YOUR_CHAT_ID>&text=Test message"
```

---

## 🔒 Security Tips

1. **Never commit your bot token** to public repositories
2. Use **environment variables** in production:

```python
import os
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
```

Then run:
```bash
export TELEGRAM_BOT_TOKEN="your_token"
export TELEGRAM_CHAT_ID="your_chat_id"
python main.py
```

---

## 📝 That's It!

You're all set up! Now you'll never miss a message from your website visitors. 🚀

