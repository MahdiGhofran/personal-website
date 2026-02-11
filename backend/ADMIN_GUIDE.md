# 📝 Blog Admin Dashboard Guide

Simple guide to write and publish blog posts.

## 🚀 Access the Admin Dashboard

1. **Start the backend:**
```bash
cd backend
source venv/bin/activate
python main.py
```

2. **Open in browser:**
```
http://localhost:8000/admin
```

3. **Enter credentials:**
- Username: `mahdi` (change in main.py)
- Password: `changeme123` (change in main.py)

---

## ✍️ Writing a Blog Post

### 1. Click "Write Post" tab

### 2. Fill in the form:

| Field | Description | Required |
|-------|-------------|----------|
| **Title** | Your post title | Yes |
| **Category** | DevOps, AI/ML, Tutorial, etc. | Yes |
| **Tags** | Comma-separated keywords | No |
| **Excerpt** | Brief description (auto-generated if empty) | No |
| **Content** | Full post content (Markdown supported) | Yes |
| **Publish** | Publish immediately or save as draft | No |
| **Featured** | Show on homepage featured section | No |

### 3. Click "Publish Post"

---

## 📄 Markdown Syntax

You can use Markdown in your content:

```markdown
# Heading 1
## Heading 2
### Heading 3

**Bold text** and *italic text*

- Bullet point 1
- Bullet point 2

1. Numbered item 1
2. Numbered item 2

[Link text](https://example.com)

![Image alt](https://example.com/image.jpg)

> Blockquote

`inline code`

```python
# Code block
def hello():
    print("Hello World!")
```
```

---

## 📋 Managing Posts

### View All Posts
1. Click "All Posts" tab
2. See all your posts with status

### Delete a Post
1. Click "All Posts" tab
2. Find the post
3. Click the red trash icon
4. Confirm deletion

---

## 📬 Viewing Messages

### View Contact Messages
1. Click "Messages" tab
2. See all contact form submissions
3. Messages show:
   - Sender name & email
   - Subject
   - Full message
   - Date/time received

---

## 🔔 Telegram Notifications

When configured, you'll receive Telegram notifications for:
- New contact messages
- New blog posts published

See `TELEGRAM_SETUP.md` for setup instructions.

---

## 🔒 Security

### Change Admin Password

Edit `backend/main.py`:
```python
ADMIN_USERNAME = "your_username"
ADMIN_PASSWORD = "your_secure_password"
```

### Production Tips
- Use environment variables for credentials
- Enable HTTPS
- Restrict CORS origins
- Use a proper database (PostgreSQL)

---

## 📱 Mobile Access

The admin dashboard is mobile-friendly. Access it from any device!

---

## 🆘 Need Help?

Check the API docs: `http://localhost:8000/docs`

---

**Happy blogging! 🚀**

