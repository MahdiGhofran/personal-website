# Deployment Guide

Complete guide for deploying your personal website to various hosting platforms.

## 🌐 Domain Configuration

You've already purchased **mahdighofran.ir**. Here's how to configure it:

### DNS Configuration

Add these DNS records at your domain registrar:

**For Netlify:**
```
Type: A
Name: @
Value: 75.2.60.5

Type: CNAME
Name: www
Value: your-site-name.netlify.app
```

**For Vercel:**
```
Type: A
Name: @
Value: 76.76.21.21

Type: CNAME
Name: www
Value: cname.vercel-dns.com
```

**For Cloudflare Pages:**
```
Type: A
Name: @
Value: [Provided by Cloudflare]

Type: CNAME
Name: www
Value: [Provided by Cloudflare]
```

## 📦 Deployment Methods

### 1. Netlify (Recommended for Beginners)

**Pros:**
- Free tier with custom domain
- Automatic SSL
- Form handling built-in
- Continuous deployment from Git
- Global CDN

**Steps:**

1. **Prepare Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/MahdiGhofran/website.git
   git push -u origin main
   ```

2. **Deploy on Netlify**
   - Go to [netlify.com](https://netlify.com) and sign up
   - Click "Add new site" → "Import an existing project"
   - Choose GitHub and authorize
   - Select your repository
   - Deploy settings:
     - Build command: (leave empty)
     - Publish directory: `.` or leave empty
   - Click "Deploy site"

3. **Configure Custom Domain**
   - Go to Site settings → Domain management
   - Click "Add custom domain"
   - Enter: `mahdighofran.ir`
   - Add DNS records as shown
   - Wait for DNS propagation (up to 24 hours)

4. **Enable HTTPS**
   - Netlify automatically provisions SSL certificate
   - Force HTTPS redirect in Site settings → HTTPS

5. **Setup Contact Form** (Optional)
   - Already configured in `netlify.toml`
   - Go to Site settings → Forms
   - Enable form notifications

### 2. Vercel (Best Performance)

**Pros:**
- Lightning-fast global CDN
- Automatic SSL
- Git integration
- Zero configuration

**Steps:**

1. **Deploy on Vercel**
   - Go to [vercel.com](https://vercel.com) and sign up
   - Click "New Project"
   - Import your GitHub repository
   - Deploy (no configuration needed)

2. **Add Custom Domain**
   - Go to Project Settings → Domains
   - Add `mahdighofran.ir` and `www.mahdighofran.ir`
   - Configure DNS as instructed

### 3. GitHub Pages (Free & Simple)

**Pros:**
- Completely free
- No configuration needed
- Great for portfolios

**Cons:**
- No server-side processing (contact form needs external service)
- Custom domain requires manual DNS setup

**Steps:**

1. **Create Repository**
   - Repository name: `MahdiGhofran.github.io` (for user site)
   - Or any name for project site

2. **Push Code**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/MahdiGhofran/MahdiGhofran.github.io.git
   git push -u origin main
   ```

3. **Enable GitHub Pages**
   - Go to repository Settings → Pages
   - Source: Deploy from a branch
   - Branch: `main`, folder: `/ (root)`
   - Save

4. **Custom Domain**
   - In repository, create file `CNAME` with content: `mahdighofran.ir`
   - In your DNS:
     ```
     Type: A
     Name: @
     Value: 185.199.108.153
     
     Type: A
     Name: @
     Value: 185.199.109.153
     
     Type: A
     Name: @
     Value: 185.199.110.153
     
     Type: A
     Name: @
     Value: 185.199.111.153
     
     Type: CNAME
     Name: www
     Value: MahdiGhofran.github.io
     ```

### 4. Iranian Hosting Providers

If you prefer Iranian hosting for better local SEO and speed:

**Popular Options:**
- Hostiran.net
- Abrhost.com
- Iranserver.com
- Peykahost.com

**Steps:**

1. **Choose a Hosting Plan**
   - Shared hosting is sufficient
   - Look for: PHP support, MySQL (optional), SSL certificate

2. **Upload via FTP**
   - Use FileZilla or similar FTP client
   - Connect to your hosting
   - Upload all files to `public_html` or `www` directory

3. **Configure Domain**
   - Point your domain to hosting's nameservers
   - Or add A record pointing to hosting IP

4. **Enable SSL**
   - Most Iranian hosts offer free Let's Encrypt SSL
   - Enable in cPanel or control panel

## 🔧 Post-Deployment Configuration

### 1. Test Your Website

- [ ] All pages load correctly
- [ ] Navigation works
- [ ] Dark/Light theme toggle works
- [ ] Contact form works (if configured)
- [ ] Mobile responsive
- [ ] All links work
- [ ] Images load
- [ ] SSL certificate is active (https://)

### 2. Setup Analytics

**Google Analytics:**
```html
<!-- Add to <head> in all HTML files -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
```

**Alternative: Plausible Analytics** (Privacy-friendly)
```html
<script defer data-domain="mahdighofran.ir" src="https://plausible.io/js/script.js"></script>
```

### 3. Submit to Search Engines

1. **Google Search Console**
   - Go to [search.google.com/search-console](https://search.google.com/search-console)
   - Add property: `mahdighofran.ir`
   - Verify ownership (HTML file or DNS)
   - Submit sitemap: `https://mahdighofran.ir/sitemap.xml`

2. **Bing Webmaster Tools**
   - Go to [bing.com/webmasters](https://www.bing.com/webmasters)
   - Add site
   - Submit sitemap

3. **Yandex Webmaster** (for international reach)
   - Go to [webmaster.yandex.com](https://webmaster.yandex.com)
   - Add site
   - Submit sitemap

### 4. Setup Contact Form

Choose and implement one of these:

**Formspree:**
```javascript
// In assets/js/contact.js, replace the fetch URL:
const response = await fetch('https://formspree.io/f/YOUR_FORM_ID', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json'
    },
    body: JSON.stringify(formData)
});
```

**EmailJS:**
```javascript
emailjs.send('service_id', 'template_id', formData)
    .then(() => {
        showStatus(statusDiv, 'success', 'Message sent!');
    });
```

### 5. Performance Optimization

**Enable Compression:**
- Gzip/Brotli compression (automatic on Netlify/Vercel)
- For traditional hosting, ensure `.htaccess` is uploaded

**CDN Setup:**
- Use Cloudflare (free plan)
- Point domain DNS to Cloudflare
- Enable caching and optimization

**Image Optimization:**
- Compress images before uploading
- Use WebP format for better compression
- Tools: TinyPNG, Squoosh

### 6. Security Checklist

- [ ] HTTPS enabled and forced
- [ ] Security headers configured (in `.htaccess` or platform settings)
- [ ] No sensitive information in code
- [ ] Regular backups enabled
- [ ] Strong passwords for hosting/FTP
- [ ] 2FA enabled on hosting account

## 🔄 Continuous Deployment

### Automatic Deployment from Git

**Netlify/Vercel:**
- Push to `main` branch → automatic deployment
- No additional configuration needed

**GitHub Actions:**
- Included workflow in `.github/workflows/deploy.yml`
- Automatically deploys to GitHub Pages on push

### Manual Deployment

**FTP Upload:**
```bash
# Using lftp
lftp -u username,password ftp.yourhost.com
cd public_html
mirror -R website/ .
```

## 🌍 Persian SEO Optimization

### For Iranian Users

1. **Submit to Iranian Search Engines:**
   - Register on [Yooz.ir](https://yooz.ir) (if still active)
   - Optimize for Persian keywords

2. **Persian Content:**
   - Add Persian meta descriptions
   - Create Persian blog posts
   - Use Persian keywords naturally

3. **Local Backlinks:**
   - Register on Virgool.io
   - Create profile on Quera.ir
   - Join Iranian tech communities

4. **Social Media:**
   - Share on LinkedIn (Persian post)
   - Share on Telegram channels
   - Join Iranian developer communities

## 📊 Monitoring & Maintenance

### Regular Tasks

**Weekly:**
- Check website is online and loading correctly
- Monitor contact form submissions

**Monthly:**
- Review analytics
- Update content if needed
- Check for broken links

**Quarterly:**
- Renew SSL certificate (usually automatic)
- Review and update resume
- Add new blog posts or projects

### Monitoring Tools

1. **UptimeRobot** - Free uptime monitoring
2. **Google Analytics** - Traffic analysis
3. **Google Search Console** - SEO performance
4. **PageSpeed Insights** - Performance monitoring

## 🆘 Troubleshooting

### Common Issues

**Site not loading:**
- Check DNS propagation: [whatsmydns.net](https://whatsmydns.net)
- Clear browser cache
- Wait up to 24 hours for DNS changes

**Contact form not working:**
- Check browser console for errors
- Verify form backend configuration
- Check CORS settings if using custom API

**Theme toggle not working:**
- Check browser console for JavaScript errors
- Ensure `theme.js` is loaded

**SSL certificate issues:**
- Wait for automatic provisioning (can take up to 24 hours)
- Check domain is properly configured
- Contact hosting support

## 📞 Support

If you need help:
- Check documentation for your hosting provider
- Contact hosting support
- Search for specific error messages
- Open issue on GitHub repository

---

Good luck with your deployment! 🚀

