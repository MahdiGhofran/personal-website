# Quick Start Guide

Get your personal website up and running in minutes!

## 🚀 5-Minute Setup

### Step 1: Prepare Your Content

1. **Add Your Profile Photo**
   - Replace `assets/images/profile-placeholder.svg`
   - Use a 400x400px photo (JPG or PNG)
   - Rename to `profile.jpg` or keep as SVG

2. **Update Contact Information**
   - Open each HTML file
   - Search for: `mahdi.ghofran.dev@gmail.com`
   - Replace with your email
   - Update social media links

3. **Customize Bio**
   - Edit the bio text in `index.html`
   - Update the "About Me" section in `about.html`

### Step 2: Test Locally

**Option A: Run both client and backend (full site with contact form)**

Use two terminals:

**Terminal 1 – Backend API (port 8000):**
```bash
cd backend
pip install -r requirements.txt
python main.py
```

**Terminal 2 – Website (port 5500):**
```bash
cd website
python -m http.server 5500
```

Then open:
- **Website:** http://localhost:5500  
- **API docs:** http://localhost:8000/docs  

The contact form is already configured to use `http://localhost:8000/api/contact`.

**Option B: Website only (no contact form submission)**

Open `index.html` in your browser, or run a local server:

```bash
# Python
python -m http.server 5500

# Node.js
npx http-server -p 5500

# PHP
php -S localhost:5500
```

Visit `http://localhost:5500`

### Step 3: Deploy (Choose One)

#### Option A: Netlify (Easiest)

1. Create GitHub repository
2. Push your code:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YourUsername/website.git
   git push -u origin main
   ```
3. Go to [netlify.com](https://netlify.com)
4. Click "Add new site" → Import from Git
5. Select your repository
6. Click "Deploy"

**Add Custom Domain:**
- Site settings → Domain management
- Add `mahdighofran.ir`
- Update DNS:
  ```
  A Record: @ → 75.2.60.5
  CNAME: www → your-site.netlify.app
  ```

#### Option B: Vercel

1. Push to GitHub (same as above)
2. Go to [vercel.com](https://vercel.com)
3. Import repository
4. Deploy
5. Add custom domain in settings

#### Option C: GitHub Pages

1. Create repository named `YourUsername.github.io`
2. Push code
3. Go to Settings → Pages
4. Enable Pages from `main` branch
5. Visit `https://YourUsername.github.io`

### Step 4: Setup Contact Form

Choose one option:

**Formspree (Recommended):**
1. Sign up at [formspree.io](https://formspree.io)
2. Create form, get ID
3. Edit `assets/js/contact.js`:
   ```javascript
   const response = await fetch('https://formspree.io/f/YOUR_ID', {
       method: 'POST',
       headers: {'Content-Type': 'application/json'},
       body: JSON.stringify(formData)
   });
   ```

**Netlify Forms:**
Add to `contact.html` form tag:
```html
<form id="contact-form" data-netlify="true" name="contact">
```

### Step 5: SEO Setup

1. **Submit to Google:**
   - [Google Search Console](https://search.google.com/search-console)
   - Add property: `mahdighofran.ir`
   - Verify ownership
   - Submit sitemap: `https://mahdighofran.ir/sitemap.xml`

2. **Update Sitemap:**
   - Edit `sitemap.xml`
   - Update dates and URLs

3. **Social Media:**
   - Link from GitHub profile
   - Link from LinkedIn
   - Share on social media

## ✅ Checklist

Before going live:

- [ ] Profile photo added
- [ ] Contact information updated
- [ ] Bio and about section customized
- [ ] All pages tested in browser
- [ ] Dark/light theme working
- [ ] Mobile responsive checked
- [ ] Contact form configured
- [ ] Custom domain connected
- [ ] HTTPS enabled
- [ ] Sitemap submitted to Google

## 📝 Content Updates

### Add Blog Post

1. Copy an existing post card from `blog.html`
2. Update content:
   ```html
   <article class="blog-post-card" data-categories="devops">
       <div class="post-meta">
           <span class="post-date">Nov 15, 2024</span>
           <span class="post-category">DevOps</span>
       </div>
       <h2><a href="blog/my-post.html">My Post Title</a></h2>
       <p class="post-excerpt">Description...</p>
       <div class="post-footer">
           <span class="read-time">⏱ 5 min read</span>
           <a href="blog/my-post.html" class="read-more">Read more →</a>
       </div>
   </article>
   ```

### Update Resume

Edit `resume.html` with your latest:
- Experience
- Education
- Skills
- Projects

Print resume: Click "Download PDF" button or Ctrl+P

### Add Project

Edit `projects.html`, add new project card:
```html
<div class="project-card">
    <div class="project-header">
        <h2>🚀 Your Project Name</h2>
        <div class="project-tags">
            <span class="tag">Python</span>
            <span class="tag">Docker</span>
        </div>
    </div>
    <div class="project-content">
        <p>Project description...</p>
        <div class="project-tech">
            <strong>Technologies:</strong> Python, Docker, etc.
        </div>
    </div>
</div>
```

## 🎨 Customization

### Change Colors

Edit `assets/css/style.css`:
```css
:root {
    --accent-color: #2c5aa0;  /* Your brand color */
    --bg-primary: #f5f5f5;     /* Background */
}
```

### Change Fonts

```css
:root {
    --font-mono: 'Your Mono Font', monospace;
    --font-sans: 'Your Sans Font', sans-serif;
}
```

## 🆘 Need Help?

**Common Issues:**

1. **Site not loading?**
   - Check DNS (takes up to 24 hours)
   - Clear browser cache

2. **Form not working?**
   - Check browser console
   - Verify backend configuration

3. **Theme not toggling?**
   - Ensure JavaScript is enabled
   - Check browser console for errors

**Get Support:**
- Read full documentation in `README.md`
- Check `DEPLOYMENT.md` for detailed deployment guide
- Contact: mahdi.ghofran.dev@gmail.com

## 🎯 Next Steps

After launch:
1. Write your first blog post
2. Share on social media
3. Monitor with Google Analytics
4. Regularly update content
5. Engage with visitors

---

**Congratulations! Your website is ready! 🎉**

