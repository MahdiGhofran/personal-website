# Quick Setup Guide

## 1. Install Python Backend

```bash
cd backend
pip install -r requirements.txt
python main.py
```

The API will be running at `http://localhost:8000`

## 2. Test Website

The website should already be running from before:
```bash
cd ../website
python -m http.server 8000
```

Visit: `http://localhost:8000`

## 3. Test Contact Form

1. Go to Contact page
2. Fill in the form
3. Submit
4. Check `backend/data/contacts.json` for the submission

## 4. Access Admin Panel

Visit `http://localhost:8000/docs` and click "Authorize":
- Username: `mahdi`
- Password: `changeme123`

**⚠️ IMPORTANT: Change these credentials before deploying!**

## 5. Create Your First Blog Post

In the API docs (`http://localhost:8000/docs`):
1. Authorize with admin credentials
2. Find `POST /api/admin/blog/posts`
3. Click "Try it out"
4. Enter your blog post:

```json
{
  "title": "Hello World",
  "content": "This is my first blog post!",
  "excerpt": "My first post",
  "category": "Personal",
  "tags": ["introduction"],
  "published": true
}
```

5. Execute

## 6. Production Deployment

### Update API URL

In `website/assets/js/contact.js`, change:
```javascript
const API_ENDPOINT = 'https://api.mahdighofran.ir/api/contact';
```

### Deploy Backend

**Option A: Docker**
```bash
cd backend
docker-compose up -d
```

**Option B: VPS**
```bash
# On your server
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

**Option C: Cloud Platform**
- Heroku
- Railway.app
- DigitalOcean App Platform
- AWS Lambda (with Mangum)

### Security Checklist

- [ ] Change admin username and password
- [ ] Update CORS origins to your domain
- [ ] Enable HTTPS
- [ ] Set up rate limiting
- [ ] Configure firewall rules
- [ ] Set up monitoring

## 7. Troubleshooting

**CORS Error?**
Update `backend/main.py`:
```python
allow_origins=["https://mahdighofran.ir"]
```

**Can't connect to API?**
- Check if backend is running
- Check firewall rules
- Verify API_ENDPOINT URL

**Form not submitting?**
- Check browser console for errors
- Verify API is accessible
- Check CORS settings

## Need Help?

Contact: mahdi.ghofran.dev@gmail.com

