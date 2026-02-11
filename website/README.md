# Mahdi Ghofran Personal Website

A minimal, nostalgic personal website and blog built with pure HTML, CSS, and JavaScript. No frameworks, no build tools—just clean, simple web development.

🌐 **Live Site:** [mahdighofran.ir](https://mahdighofran.ir)

## ✨ Features

- **Minimal & Nostalgic Design** - Clean, retro-inspired aesthetic
- **Dark/Light Theme Toggle** - Automatic theme based on system preference with manual override
- **Fully Responsive** - Works beautifully on all devices
- **SEO Optimized** - Complete meta tags, structured data, sitemap
- **Fast & Lightweight** - No external dependencies, lightning-fast load times
- **Accessible** - Semantic HTML, ARIA labels, keyboard navigation
- **Blog System** - Dynamic filtering and categorization
- **Contact Form** - Ready to integrate with Formspree, Netlify Forms, or custom backend
- **Print-Friendly Resume** - Professional resume page with print styling

## 📁 Project Structure

```
website/
├── index.html              # Homepage
├── about.html              # About page
├── blog.html               # Blog listing
├── projects.html           # Projects showcase
├── resume.html             # Resume/CV
├── contact.html            # Contact form
├── 404.html                # Custom 404 page
├── sitemap.xml             # SEO sitemap
├── robots.txt              # Search engine directives
├── .htaccess               # Apache configuration
├── netlify.toml            # Netlify deployment config
├── vercel.json             # Vercel deployment config
├── assets/
│   ├── css/
│   │   ├── style.css       # Main styles
│   │   └── theme.css       # Theme & component styles
│   ├── js/
│   │   ├── main.js         # Main JavaScript
│   │   ├── theme.js        # Theme management
│   │   ├── blog.js         # Blog filtering
│   │   └── contact.js      # Contact form handler
│   └── images/
│       ├── profile-placeholder.svg
│       └── favicon.ico
└── .github/
    └── workflows/
        └── deploy.yml      # GitHub Pages deployment
```

## 🚀 Quick Start

### Local Development

1. Clone or download this repository
2. Open `index.html` in your browser
3. That's it! No build process needed.

For a better development experience, use a local server:

```bash
# Using Python 3
python -m http.server 8000

# Using Node.js
npx http-server

# Using PHP
php -S localhost:8000
```

Then visit `http://localhost:8000`

## 🌐 Deployment Options

### Option 1: Netlify (Recommended)

1. Push your code to GitHub
2. Go to [netlify.com](https://netlify.com)
3. Click "Add new site" → "Import an existing project"
4. Connect your GitHub repository
5. Deploy settings:
   - Build command: (leave empty)
   - Publish directory: `.` or `/`
6. Click "Deploy site"

**Custom Domain Setup:**
- Go to Site settings → Domain management
- Add custom domain: `mahdighofran.ir`
- Configure DNS as instructed by Netlify

### Option 2: Vercel

1. Push your code to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Click "New Project"
4. Import your GitHub repository
5. Deploy with default settings

### Option 3: GitHub Pages

1. Push your code to GitHub
2. Go to repository Settings → Pages
3. Source: Deploy from a branch
4. Branch: `main`, folder: `/ (root)`
5. Save

Or use the included GitHub Actions workflow (`.github/workflows/deploy.yml`)

### Option 4: Traditional Hosting

Upload files via FTP to any web hosting provider:

1. Connect via FTP to your hosting
2. Upload all files to `public_html` or `www` directory
3. Ensure `.htaccess` is uploaded (if using Apache)

## ⚙️ Configuration

### Update Personal Information

1. **Contact Details** - Update in all HTML files:
   - Email: `mahdi.ghofran.dev@gmail.com`
   - Phone: Add if needed
   - Location: Tehran, Iran

2. **Social Links** - Update in all HTML files:
   - GitHub: `https://github.com/MahdiGhofran`
   - LinkedIn: `https://www.linkedin.com/in/mahdi-ghofran-997658390/`

3. **Structured Data** - Update in `index.html` (Schema.org JSON-LD)

4. **Sitemap** - Update dates in `sitemap.xml` after content changes

### Setup Contact Form

The contact form requires a backend. Choose one:

#### Option A: Formspree (Easiest)

1. Sign up at [formspree.io](https://formspree.io)
2. Create a new form
3. Get your form endpoint
4. Update `assets/js/contact.js`:

```javascript
const response = await fetch('https://formspree.io/f/YOUR_FORM_ID', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(formData)
});
```

#### Option B: Netlify Forms

1. Add to `<form>` tag in `contact.html`:
```html
<form id="contact-form" data-netlify="true" name="contact">
```

2. Add hidden input:
```html
<input type="hidden" name="form-name" value="contact" />
```

3. Netlify handles the rest automatically

#### Option C: Custom Backend

Create your own API endpoint and update the fetch URL in `contact.js`

### Add Your Profile Photo

Replace `assets/images/profile-placeholder.svg` with your photo:
- Recommended size: 400x400px or larger
- Format: JPG or PNG
- Update filename in all HTML files if needed

## 🎨 Customization

### Colors & Theme

Edit CSS variables in `assets/css/style.css`:

```css
:root {
    --accent-color: #2c5aa0;  /* Primary color */
    --bg-primary: #f5f5f5;     /* Background */
    /* ... more variables */
}
```

### Fonts

Change fonts in CSS variables:

```css
:root {
    --font-mono: 'Courier New', monospace;
    --font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}
```

### Add Blog Posts

1. Create a new HTML file in `blog/` directory (create if needed)
2. Add entry in `blog.html`:

```html
<article class="blog-post-card" data-categories="devops tutorial">
    <div class="post-meta">
        <span class="post-date">Nov 15, 2024</span>
        <span class="post-category">DevOps</span>
    </div>
    <h2><a href="blog/your-post.html">Your Post Title</a></h2>
    <p class="post-excerpt">Brief description...</p>
    <div class="post-footer">
        <span class="read-time">⏱ 10 min read</span>
        <a href="blog/your-post.html" class="read-more">Read more →</a>
    </div>
</article>
```

## 🔍 SEO Optimization

### Already Implemented

✅ Meta tags (title, description, keywords)  
✅ Open Graph tags for social media  
✅ Twitter Card tags  
✅ Structured data (Schema.org)  
✅ Sitemap.xml  
✅ Robots.txt  
✅ Semantic HTML  
✅ Alt tags for images  
✅ Descriptive URLs

### Additional Steps

1. **Submit Sitemap to Search Engines:**
   - Google Search Console: [search.google.com/search-console](https://search.google.com/search-console)
   - Bing Webmaster Tools: [bing.com/webmasters](https://www.bing.com/webmasters)

2. **Verify Domain Ownership** in Google Search Console

3. **Create Backlinks:**
   - Link from GitHub profile
   - Link from LinkedIn
   - Share on social media
   - Contribute to tech communities

4. **Content Strategy:**
   - Write quality blog posts regularly
   - Use keywords naturally: "Mahdi Ghofran", "مهدی غفران", "DevOps Engineer"
   - Add bilingual content (English & Persian)

## 📱 Browser Support

- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 📄 License

This project is open source and available for personal use. Feel free to use it as a template for your own website.

## 🤝 Contributing

Found a bug or have a suggestion? Feel free to open an issue or submit a pull request.

## 📧 Contact

**Mahdi Ghofran** | مهدی غفران

- Email: [mahdi.ghofran.dev@gmail.com](mailto:mahdi.ghofran.dev@gmail.com)
- GitHub: [@MahdiGhofran](https://github.com/MahdiGhofran)
- LinkedIn: [mahdi-ghofran-997658390](https://www.linkedin.com/in/mahdi-ghofran-997658390/)
- Website: [mahdighofran.ir](https://mahdighofran.ir)

---

**Built with ❤️ using pure HTML, CSS, and JavaScript**

