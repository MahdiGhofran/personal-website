"""
Backend API for Mahdi Ghofran Personal Website
FastAPI backend with Telegram notifications and blog management
"""

from fastapi import FastAPI, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, EmailStr, field_validator
from typing import List, Optional
from datetime import datetime
import json
import os
import re
import html
from pathlib import Path
import secrets
import httpx
import asyncio
from collections import defaultdict
import time

app = FastAPI(title="Mahdi Ghofran Website API", version="2.1.0")

# Security
security = HTTPBasic()

# ===========================================
# RATE LIMITING (in-memory, per-IP)
# ===========================================
_rate_limit_store: dict = defaultdict(list)
RATE_LIMIT_MAX_REQUESTS = 5       # max contact submissions
RATE_LIMIT_WINDOW_SECONDS = 300   # per 5-minute window


def _check_rate_limit(client_ip: str):
    """Raise 429 if the client exceeds the contact-form rate limit."""
    now = time.time()
    # Prune old entries
    _rate_limit_store[client_ip] = [
        t for t in _rate_limit_store[client_ip]
        if now - t < RATE_LIMIT_WINDOW_SECONDS
    ]
    if len(_rate_limit_store[client_ip]) >= RATE_LIMIT_MAX_REQUESTS:
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please try again later."
        )
    _rate_limit_store[client_ip].append(now)

# ==========================================
# CONFIGURATION - Environment Variables
# ==========================================
from dotenv import load_dotenv
load_dotenv()

# Admin credentials (set via environment variables)
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "changeme")  # CHANGE THIS!

# CORS - restrict to your domain(s) in production
ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS",
    "https://mahdighofran.ir,http://localhost:5500,http://localhost:8080,http://127.0.0.1:5500"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in ALLOWED_ORIGINS],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# Data storage paths
DATA_DIR = Path("data")
CONTACTS_FILE = DATA_DIR / "contacts.json"
BLOG_POSTS_FILE = DATA_DIR / "blog_posts.json"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

# Telegram Bot Configuration
# 1. Create a bot via @BotFather on Telegram
# 2. Get your chat ID via @userinfobot or @getidsbot
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# ==========================================


# ===========================================
# INPUT SANITIZATION
# ===========================================
def sanitize_text(value: str) -> str:
    """Strip HTML tags and excessive whitespace from user input."""
    cleaned = re.sub(r'<[^>]+>', '', value)        # strip HTML tags
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()  # collapse whitespace
    return cleaned


# Models
class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str
    timestamp: Optional[datetime] = None

    @field_validator('name')
    @classmethod
    def validate_name(cls, v: str) -> str:
        v = sanitize_text(v)
        if len(v) < 2:
            raise ValueError('Name must be at least 2 characters')
        if len(v) > 100:
            raise ValueError('Name must be at most 100 characters')
        return v

    @field_validator('subject')
    @classmethod
    def validate_subject(cls, v: str) -> str:
        v = sanitize_text(v)
        if len(v) < 2:
            raise ValueError('Subject must be at least 2 characters')
        if len(v) > 200:
            raise ValueError('Subject must be at most 200 characters')
        return v

    @field_validator('message')
    @classmethod
    def validate_message(cls, v: str) -> str:
        v = sanitize_text(v)
        if len(v) < 10:
            raise ValueError('Message must be at least 10 characters')
        if len(v) > 5000:
            raise ValueError('Message must be at most 5000 characters')
        return v


class BlogPost(BaseModel):
    id: Optional[str] = None
    title: str
    slug: Optional[str] = None
    content: str
    excerpt: Optional[str] = None
    category: str
    tags: List[str] = []
    author: str = "Mahdi Ghofran"
    author_title: str = "DevOps Engineer & Full-Stack Developer"
    published: bool = True
    featured: bool = False
    read_time: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None


# Helper functions
def load_json_file(file_path: Path):
    """Load JSON data from file"""
    if not file_path.exists():
        return []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Could not load {file_path}: {e}")
        return []


def save_json_file(file_path: Path, data):
    """Save JSON data to file"""
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False, default=str)


def verify_admin(credentials: HTTPBasicCredentials = Depends(security)):
    """Verify admin credentials"""
    correct_username = secrets.compare_digest(credentials.username, ADMIN_USERNAME)
    correct_password = secrets.compare_digest(credentials.password, ADMIN_PASSWORD)
    if not (correct_username and correct_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return credentials.username


def generate_slug(title: str) -> str:
    """Generate URL-friendly slug from title"""
    slug = title.lower()
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[\s_-]+', '-', slug)
    slug = slug.strip('-')
    return slug


def calculate_read_time(content: str) -> int:
    """Calculate estimated read time in minutes"""
    words = len(content.split())
    return max(1, round(words / 200))  # Average 200 words per minute


async def send_telegram_notification(message: str):
    """Send notification to Telegram"""
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram not configured. Skipping notification.")
        return False
    
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message,
            "parse_mode": "HTML"
        }
        
        print(f"Sending Telegram notification to chat_id: {TELEGRAM_CHAT_ID}")
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(url, json=payload)
            
            print(f"Telegram API response status: {response.status_code}")
            
            if response.status_code == 200:
                print("[OK] Telegram notification sent successfully!")
                return True
            else:
                error_data = response.json()
                print(f"[ERROR] Telegram API error: {error_data}")
                
                # Common error messages
                if "chat not found" in str(error_data).lower():
                    print("[TIP] Make sure you've started a conversation with your bot!")
                    print("   Open Telegram, search for your bot, and click 'Start'")
                
                return False
    except httpx.TimeoutException:
        print("[ERROR] Telegram request timed out. Check your internet connection.")
        return False
    except Exception as e:
        print(f"[ERROR] Failed to send Telegram notification: {type(e).__name__}: {e}")
        return False


# Routes

@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "Mahdi Ghofran Personal Website API",
        "version": "2.0.0",
        "endpoints": {
            "contact": "/api/contact",
            "blog_posts": "/api/blog/posts",
            "admin": "/admin",
            "test_telegram": "/api/test-telegram"
        }
    }


@app.get("/api/test-telegram")
async def test_telegram(admin: str = Depends(verify_admin)):
    """Test Telegram notification (Admin only)"""
    test_message = """
🧪 <b>Test Message</b>

This is a test notification from your website API!

✅ If you see this, Telegram is working correctly.

🕐 Sent at: """ + datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    success = await send_telegram_notification(test_message)
    
    if success:
        return {"success": True, "message": "Test message sent! Check your Telegram."}
    else:
        return {
            "success": False, 
            "message": "Failed to send. Check server logs for details.",
            "tips": [
                "1. Make sure TELEGRAM_CHAT_ID is your numeric ID (get it from @userinfobot)",
                "2. Open your bot in Telegram and click 'Start'",
                "3. Check if the bot token is correct"
            ]
        }


# ==========================================
# CONTACT FORM ENDPOINTS
# ==========================================

@app.post("/api/contact")
async def submit_contact_form(message: ContactMessage, request: Request):
    """Submit contact form and send Telegram notification (rate-limited)"""
    try:
        # Rate limit by client IP
        client_ip = request.client.host if request.client else "unknown"
        _check_rate_limit(client_ip)

        # Add timestamp
        message.timestamp = datetime.now()
        
        # Load existing contacts
        contacts = load_json_file(CONTACTS_FILE)
        
        # Add new contact
        contacts.append(message.model_dump())
        
        # Save to file
        save_json_file(CONTACTS_FILE, contacts)
        
        # Send Telegram notification (HTML-escape user input to prevent injection)
        safe_name = html.escape(message.name)
        safe_email = html.escape(str(message.email))
        safe_subject = html.escape(message.subject)
        safe_message = html.escape(message.message)
        telegram_message = f"""
📬 <b>New Contact Message!</b>

👤 <b>From:</b> {safe_name}
📧 <b>Email:</b> {safe_email}
📝 <b>Subject:</b> {safe_subject}

💬 <b>Message:</b>
{safe_message}

🕐 <i>{message.timestamp.strftime('%Y-%m-%d %H:%M')}</i>
"""
        await send_telegram_notification(telegram_message)
        
        return {
            "success": True,
            "message": "Thank you for your message! I'll get back to you soon."
        }
    except HTTPException:
        raise
    except Exception as e:
        print(f"Contact form error: {type(e).__name__}: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred. Please try again later.")


@app.get("/api/admin/contacts")
async def get_contacts(admin: str = Depends(verify_admin)):
    """Get all contact messages (Admin only)"""
    contacts = load_json_file(CONTACTS_FILE)
    return {"contacts": contacts, "total": len(contacts)}


# ==========================================
# BLOG POST ENDPOINTS
# ==========================================

@app.get("/api/blog/posts")
async def get_blog_posts(published_only: bool = True, category: str = None):
    """Get all blog posts"""
    posts = load_json_file(BLOG_POSTS_FILE)
    
    if published_only:
        posts = [p for p in posts if p.get("published", True)]
    
    if category:
        posts = [p for p in posts if p.get("category", "").lower() == category.lower()]
    
    # Sort by date (newest first)
    posts.sort(key=lambda x: x.get("created_at", ""), reverse=True)
    
    return {"posts": posts, "total": len(posts)}


@app.get("/api/blog/posts/{post_id}")
async def get_blog_post(post_id: str):
    """Get a single blog post by ID or slug"""
    posts = load_json_file(BLOG_POSTS_FILE)
    post = next((p for p in posts if p.get("id") == post_id or p.get("slug") == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@app.post("/api/admin/blog/posts")
async def create_blog_post(post: BlogPost, admin: str = Depends(verify_admin)):
    """Create a new blog post (Admin only)"""
    try:
        # Generate ID and metadata
        post.id = f"post-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        post.slug = generate_slug(post.title)
        post.created_at = datetime.now()
        post.updated_at = datetime.now()
        post.read_time = calculate_read_time(post.content)
        
        # Generate excerpt if not provided
        if not post.excerpt:
            post.excerpt = post.content[:200].strip() + "..." if len(post.content) > 200 else post.content
        
        # Load existing posts
        posts = load_json_file(BLOG_POSTS_FILE)
        
        # Add new post
        posts.append(post.model_dump())
        
        # Save to file
        save_json_file(BLOG_POSTS_FILE, posts)
        
        # Send Telegram notification
        telegram_message = f"""
📝 <b>New Blog Post Published!</b>

📰 <b>Title:</b> {post.title}
📂 <b>Category:</b> {post.category}
🏷 <b>Tags:</b> {', '.join(post.tags)}
⏱ <b>Read time:</b> {post.read_time} min

🔗 <a href="https://mahdighofran.ir/blog/{post.slug}">View Post</a>
"""
        await send_telegram_notification(telegram_message)
        
        return {"success": True, "post": post, "message": "Post created successfully"}
    except HTTPException:
        raise
    except Exception as e:
        print(f"Blog post creation error: {type(e).__name__}: {e}")
        raise HTTPException(status_code=500, detail="An internal error occurred while creating the post.")


@app.put("/api/admin/blog/posts/{post_id}")
async def update_blog_post(post_id: str, post: BlogPost, admin: str = Depends(verify_admin)):
    """Update a blog post (Admin only)"""
    try:
        posts = load_json_file(BLOG_POSTS_FILE)
        
        # Find post index
        post_index = next((i for i, p in enumerate(posts) if p.get("id") == post_id), None)
        if post_index is None:
            raise HTTPException(status_code=404, detail="Post not found")
        
        # Update post
        post.id = post_id
        post.slug = generate_slug(post.title)
        post.updated_at = datetime.now()
        post.created_at = posts[post_index].get("created_at")
        post.read_time = calculate_read_time(post.content)
        
        if not post.excerpt:
            post.excerpt = post.content[:200].strip() + "..." if len(post.content) > 200 else post.content
        
        posts[post_index] = post.model_dump()
        
        # Save to file
        save_json_file(BLOG_POSTS_FILE, posts)
        
        return {"success": True, "post": post, "message": "Post updated successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/api/admin/blog/posts/{post_id}")
async def delete_blog_post(post_id: str, admin: str = Depends(verify_admin)):
    """Delete a blog post (Admin only)"""
    try:
        posts = load_json_file(BLOG_POSTS_FILE)
        
        # Filter out the post
        updated_posts = [p for p in posts if p.get("id") != post_id]
        
        if len(updated_posts) == len(posts):
            raise HTTPException(status_code=404, detail="Post not found")
        
        # Save to file
        save_json_file(BLOG_POSTS_FILE, updated_posts)
        
        return {"success": True, "message": "Post deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==========================================
# ADMIN DASHBOARD
# ==========================================

@app.get("/admin", response_class=HTMLResponse)
async def admin_dashboard():
    """Simple admin dashboard for blog management"""
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard - Mahdi Ghofran</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.2/css/all.min.css">
    <style>
        :root {
            --bg: #1a1a2e;
            --bg-card: #16213e;
            --accent: #0f3460;
            --highlight: #e94560;
            --text: #eaeaea;
            --text-muted: #a0a0a0;
        }
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: var(--bg);
            color: var(--text);
            min-height: 100vh;
            padding: 2rem;
        }
        .container { max-width: 1000px; margin: 0 auto; }
        h1 { margin-bottom: 2rem; color: var(--highlight); }
        h2 { margin: 1.5rem 0 1rem; border-bottom: 1px solid var(--accent); padding-bottom: 0.5rem; }
        
        .card {
            background: var(--bg-card);
            border-radius: 10px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
            border: 1px solid var(--accent);
        }
        
        .form-group { margin-bottom: 1rem; }
        label { display: block; margin-bottom: 0.5rem; color: var(--text-muted); font-size: 0.9rem; }
        input, textarea, select {
            width: 100%;
            padding: 0.8rem;
            border: 1px solid var(--accent);
            border-radius: 5px;
            background: var(--bg);
            color: var(--text);
            font-size: 1rem;
        }
        input:focus, textarea:focus, select:focus {
            outline: none;
            border-color: var(--highlight);
        }
        textarea { min-height: 300px; resize: vertical; font-family: 'Courier New', monospace; }
        
        .btn {
            display: inline-block;
            padding: 0.8rem 1.5rem;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 1rem;
            transition: all 0.3s;
        }
        .btn-primary { background: var(--highlight); color: white; }
        .btn-primary:hover { background: #c73e54; }
        .btn-secondary { background: var(--accent); color: white; }
        .btn-secondary:hover { background: #0a2540; }
        .btn-danger { background: #dc3545; color: white; }
        .btn-danger:hover { background: #c82333; }
        
        .posts-list { margin-top: 1rem; }
        .post-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem;
            background: var(--bg);
            border-radius: 5px;
            margin-bottom: 0.5rem;
        }
        .post-item h4 { margin-bottom: 0.25rem; }
        .post-item small { color: var(--text-muted); }
        .post-actions { display: flex; gap: 0.5rem; }
        .post-actions button { padding: 0.5rem 0.8rem; font-size: 0.85rem; }
        
        .contacts-list { margin-top: 1rem; }
        .contact-item {
            padding: 1rem;
            background: var(--bg);
            border-radius: 5px;
            margin-bottom: 0.5rem;
            border-left: 3px solid var(--highlight);
        }
        .contact-item h4 { color: var(--highlight); margin-bottom: 0.5rem; }
        .contact-item p { margin: 0.25rem 0; font-size: 0.9rem; }
        .contact-item .message { margin-top: 0.5rem; padding: 0.5rem; background: var(--bg-card); border-radius: 5px; }
        
        .status { padding: 1rem; border-radius: 5px; margin: 1rem 0; display: none; }
        .status.success { background: #28a745; display: block; }
        .status.error { background: #dc3545; display: block; }
        
        .tabs { display: flex; gap: 0.5rem; margin-bottom: 1.5rem; }
        .tab { padding: 0.8rem 1.5rem; background: var(--accent); border-radius: 5px; cursor: pointer; }
        .tab.active { background: var(--highlight); }
        
        .checkbox-group { display: flex; align-items: center; gap: 0.5rem; }
        .checkbox-group input { width: auto; }
        
        @media (max-width: 768px) {
            body { padding: 1rem; }
            .post-item { flex-direction: column; align-items: flex-start; gap: 0.5rem; }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1><i class="fas fa-cog"></i> Admin Dashboard</h1>
        
        <div class="tabs">
            <div class="tab active" onclick="showTab('write')"><i class="fas fa-pen"></i> Write Post</div>
            <div class="tab" onclick="showTab('posts')"><i class="fas fa-list"></i> All Posts</div>
            <div class="tab" onclick="showTab('contacts')"><i class="fas fa-envelope"></i> Messages</div>
        </div>
        
        <div id="status" class="status"></div>
        
        <!-- Write Post Tab -->
        <div id="tab-write" class="tab-content">
            <div class="card">
                <h2><i class="fas fa-pen"></i> Write New Post</h2>
                <form id="post-form">
                    <div class="form-group">
                        <label for="title">Title *</label>
                        <input type="text" id="title" name="title" required placeholder="Enter post title...">
                    </div>
                    
                    <div class="form-group">
                        <label for="category">Category *</label>
                        <select id="category" name="category" required>
                            <option value="">Select category...</option>
                            <option value="DevOps">DevOps</option>
                            <option value="Automation">Automation</option>
                            <option value="AI/ML">AI/ML</option>
                            <option value="Robotics">Robotics</option>
                            <option value="Tutorial">Tutorial</option>
                            <option value="Personal">Personal</option>
                        </select>
                    </div>
                    
                    <div class="form-group">
                        <label for="tags">Tags (comma separated)</label>
                        <input type="text" id="tags" name="tags" placeholder="docker, kubernetes, devops">
                    </div>
                    
                    <div class="form-group">
                        <label for="excerpt">Excerpt (optional - auto-generated if empty)</label>
                        <input type="text" id="excerpt" name="excerpt" placeholder="Brief description of the post...">
                    </div>
                    
                    <div class="form-group">
                        <label for="content">Content * (Markdown supported)</label>
                        <textarea id="content" name="content" required placeholder="Write your post content here...

# Heading 1
## Heading 2

**Bold text** and *italic text*

- List item 1
- List item 2

```python
# Code block
print('Hello World')
```"></textarea>
                    </div>
                    
                    <div class="form-group checkbox-group">
                        <input type="checkbox" id="published" name="published" checked>
                        <label for="published">Publish immediately</label>
                    </div>
                    
                    <div class="form-group checkbox-group">
                        <input type="checkbox" id="featured" name="featured">
                        <label for="featured">Featured post</label>
                    </div>
                    
                    <button type="submit" class="btn btn-primary">
                        <i class="fas fa-paper-plane"></i> Publish Post
                    </button>
                </form>
            </div>
        </div>
        
        <!-- All Posts Tab -->
        <div id="tab-posts" class="tab-content" style="display: none;">
            <div class="card">
                <h2><i class="fas fa-list"></i> All Posts</h2>
                <button class="btn btn-secondary" onclick="loadPosts()">
                    <i class="fas fa-sync"></i> Refresh
                </button>
                <div id="posts-list" class="posts-list">Loading...</div>
            </div>
        </div>
        
        <!-- Contacts Tab -->
        <div id="tab-contacts" class="tab-content" style="display: none;">
            <div class="card">
                <h2><i class="fas fa-envelope"></i> Contact Messages</h2>
                <button class="btn btn-secondary" onclick="loadContacts()">
                    <i class="fas fa-sync"></i> Refresh
                </button>
                <div id="contacts-list" class="contacts-list">Loading...</div>
            </div>
        </div>
    </div>
    
    <script>
        const API_BASE = '';
        let authHeader = '';

        // Escape HTML to prevent XSS when rendering user-supplied content
        function escapeHtml(text) {
            if (!text) return '';
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        // Prompt for credentials on load
        window.onload = function() {
            const username = prompt('Username:');
            const password = prompt('Password:');
            authHeader = 'Basic ' + btoa(username + ':' + password);
            loadPosts();
            loadContacts();
        };
        
        function showTab(tab) {
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.style.display = 'none');
            
            event.target.closest('.tab').classList.add('active');
            document.getElementById('tab-' + tab).style.display = 'block';
            
            if (tab === 'posts') loadPosts();
            if (tab === 'contacts') loadContacts();
        }
        
        function showStatus(message, type) {
            const status = document.getElementById('status');
            status.textContent = message;
            status.className = 'status ' + type;
            setTimeout(() => { status.className = 'status'; }, 5000);
        }
        
        // Post form submission
        document.getElementById('post-form').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const post = {
                title: document.getElementById('title').value,
                category: document.getElementById('category').value,
                tags: document.getElementById('tags').value.split(',').map(t => t.trim()).filter(t => t),
                excerpt: document.getElementById('excerpt').value,
                content: document.getElementById('content').value,
                published: document.getElementById('published').checked,
                featured: document.getElementById('featured').checked
            };
            
            try {
                const response = await fetch(API_BASE + '/api/admin/blog/posts', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': authHeader
                    },
                    body: JSON.stringify(post)
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    showStatus('Post published successfully!', 'success');
                    document.getElementById('post-form').reset();
                } else {
                    showStatus('Error: ' + result.detail, 'error');
                }
            } catch (error) {
                showStatus('Error: ' + error.message, 'error');
            }
        });
        
        // Load posts
        async function loadPosts() {
            try {
                const response = await fetch(API_BASE + '/api/blog/posts?published_only=false', {
                    headers: { 'Authorization': authHeader }
                });
                const data = await response.json();
                
                const container = document.getElementById('posts-list');
                if (data.posts.length === 0) {
                    container.innerHTML = '<p>No posts yet. Write your first post!</p>';
                    return;
                }
                
                container.innerHTML = data.posts.map(post => `
                    <div class="post-item">
                        <div>
                            <h4>${escapeHtml(post.title)}</h4>
                            <small>
                                ${post.category} • ${post.read_time || '?'} min read • 
                                ${post.published ? '✅ Published' : '📝 Draft'} •
                                ${new Date(post.created_at).toLocaleDateString()}
                            </small>
                        </div>
                        <div class="post-actions">
                            <button class="btn btn-danger" onclick="deletePost('${post.id}')">
                                <i class="fas fa-trash"></i>
                            </button>
                        </div>
                    </div>
                `).join('');
            } catch (error) {
                document.getElementById('posts-list').innerHTML = '<p>Error loading posts: ' + error.message + '</p>';
            }
        }
        
        // Delete post
        async function deletePost(id) {
            if (!confirm('Are you sure you want to delete this post?')) return;
            
            try {
                const response = await fetch(API_BASE + '/api/admin/blog/posts/' + id, {
                    method: 'DELETE',
                    headers: { 'Authorization': authHeader }
                });
                
                if (response.ok) {
                    showStatus('Post deleted successfully!', 'success');
                    loadPosts();
                } else {
                    const result = await response.json();
                    showStatus('Error: ' + result.detail, 'error');
                }
            } catch (error) {
                showStatus('Error: ' + error.message, 'error');
            }
        }
        
        // Load contacts
        async function loadContacts() {
            try {
                const response = await fetch(API_BASE + '/api/admin/contacts', {
                    headers: { 'Authorization': authHeader }
                });
                const data = await response.json();
                
                const container = document.getElementById('contacts-list');
                if (data.contacts.length === 0) {
                    container.innerHTML = '<p>No messages yet.</p>';
                    return;
                }
                
                container.innerHTML = data.contacts.reverse().map(contact => `
                    <div class="contact-item">
                        <h4>${escapeHtml(contact.subject)}</h4>
                        <p><strong>From:</strong> ${escapeHtml(contact.name)} (${escapeHtml(contact.email)})</p>
                        <p><strong>Date:</strong> ${new Date(contact.timestamp).toLocaleString()}</p>
                        <div class="message">${escapeHtml(contact.message)}</div>
                    </div>
                `).join('');
            } catch (error) {
                document.getElementById('contacts-list').innerHTML = '<p>Error loading messages: ' + error.message + '</p>';
            }
        }
    </script>
</body>
</html>
"""


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
