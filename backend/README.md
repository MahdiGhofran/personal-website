# Backend API for Mahdi Ghofran Personal Website

Simple FastAPI backend for handling contact form submissions and blog post management.

## Features

- **Contact Form API**: Receive and store contact form submissions
- **Blog Management**: CRUD operations for blog posts
- **Admin Authentication**: Basic HTTP authentication for admin endpoints
- **JSON Storage**: Simple file-based storage (can be upgraded to database)
- **CORS Enabled**: Ready for frontend integration

## Quick Start

### Local Development

1. **Install Dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Run the Server:**
```bash
python main.py
```

Or with uvicorn:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

3. **Access API:**
- API: `http://localhost:8000`
- Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Docker Deployment

1. **Build and Run:**
```bash
docker-compose up -d
```

2. **View Logs:**
```bash
docker-compose logs -f
```

3. **Stop:**
```bash
docker-compose down
```

## API Endpoints

### Public Endpoints

#### Submit Contact Form
```http
POST /api/contact
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Project Inquiry",
  "message": "Hello, I'd like to discuss..."
}
```

#### Get Published Blog Posts
```http
GET /api/blog/posts
```

#### Get Single Blog Post
```http
GET /api/blog/posts/{post_id}
```

### Admin Endpoints (Requires Authentication)

#### Get All Contact Messages
```http
GET /api/admin/contacts
Authorization: Basic base64(username:password)
```

#### Create Blog Post
```http
POST /api/admin/blog/posts
Authorization: Basic base64(username:password)
Content-Type: application/json

{
  "title": "My First Post",
  "content": "Full content here...",
  "excerpt": "Brief description",
  "category": "DevOps",
  "tags": ["docker", "kubernetes"],
  "published": true
}
```

#### Update Blog Post
```http
PUT /api/admin/blog/posts/{post_id}
Authorization: Basic base64(username:password)
Content-Type: application/json

{
  "title": "Updated Title",
  ...
}
```

#### Delete Blog Post
```http
DELETE /api/admin/blog/posts/{post_id}
Authorization: Basic base64(username:password)
```

## Security

### Change Admin Credentials

**IMPORTANT:** Before deploying, change the admin credentials in `main.py`:

```python
ADMIN_USERNAME = "your_username"
ADMIN_PASSWORD = "your_secure_password"
```

### Production Recommendations

1. **Use Environment Variables:**
```python
import os
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "changeme")
```

2. **Add Rate Limiting:**
```bash
pip install slowapi
```

3. **Use HTTPS:**
- Deploy behind a reverse proxy (Nginx, Caddy)
- Configure SSL certificates

4. **Upgrade Storage:**
- Consider PostgreSQL or MongoDB for production
- Add database migrations

## Frontend Integration

Update `website/assets/js/contact.js`:

```javascript
const response = await fetch('https://your-api-domain.com/api/contact', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(formData)
});
```

## Deployment Options

### Option 1: Deploy on Your Server

1. Install Python and dependencies
2. Run with systemd service or supervisor
3. Configure Nginx reverse proxy

### Option 2: Docker on VPS

```bash
# Copy files to server
scp -r backend/* user@your-server:/opt/blog-api/

# SSH to server
ssh user@your-server
cd /opt/blog-api

# Run with Docker
docker-compose up -d
```

### Option 3: Cloud Platforms

- **Heroku**: `git push heroku main`
- **Railway**: Connect GitHub repo
- **DigitalOcean App Platform**: Deploy from GitHub
- **AWS Lambda**: Use Mangum adapter

## Admin Panel (Optional)

You can create a simple admin panel or use the auto-generated FastAPI docs at `/docs`

To access protected endpoints in the docs:
1. Click "Authorize" button
2. Enter username and password
3. Test endpoints directly from the docs

## Data Storage

Data is stored in JSON files in the `data/` directory:
- `contacts.json`: Contact form submissions
- `blog_posts.json`: Blog posts

### Backup

```bash
# Backup data
cp -r data/ data-backup-$(date +%Y%m%d)/

# Or automate with cron
0 2 * * * cd /opt/blog-api && cp -r data/ backups/data-$(date +\%Y\%m\%d)/
```

## Monitoring

### Check API Health
```bash
curl http://localhost:8000/
```

### View Logs
```bash
# Docker
docker-compose logs -f

# Systemd
journalctl -u blog-api -f
```

## Support

For issues or questions, contact: mahdi.ghofran.dev@gmail.com

---

**Built with FastAPI** 🚀

