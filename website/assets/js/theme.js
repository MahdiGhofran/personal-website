/**
 * Theme Management (Dark/Light Mode Toggle)
 * Handles theme switching and persistence
 */

(function() {
    'use strict';
    
    const THEME_KEY = 'mahdi-ghofran-theme';
    const LANG_KEY = 'mahdi-ghofran-lang';
    
    // Initialize theme on load
    document.addEventListener('DOMContentLoaded', function() {
        initTheme();
        initLanguage();
        setupThemeToggle();
        setupLanguageToggle();
    });
    
    /**
     * Initialize theme from localStorage or system preference
     */
    function initTheme() {
        const savedTheme = localStorage.getItem(THEME_KEY);
        const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        
        const theme = savedTheme || (prefersDark ? 'dark' : 'light');
        setTheme(theme);
    }
    
    /**
     * Set the theme
     */
    function setTheme(theme) {
        document.documentElement.setAttribute('data-theme', theme);
        localStorage.setItem(THEME_KEY, theme);
        updateThemeIcon(theme);
    }
    
    /**
     * Update theme toggle button icon
     */
    function updateThemeIcon(theme) {
        const themeIcon = document.querySelector('.theme-icon');
        if (themeIcon) {
            themeIcon.textContent = theme === 'dark' ? '☀' : '◐';
        }
    }
    
    /**
     * Setup theme toggle button
     */
    function setupThemeToggle() {
        const themeToggle = document.getElementById('theme-toggle');
        
        if (themeToggle) {
            themeToggle.addEventListener('click', function() {
                const currentTheme = document.documentElement.getAttribute('data-theme');
                const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
                setTheme(newTheme);
                
                // Add a little animation feedback
                this.style.transform = 'rotate(360deg)';
                setTimeout(() => {
                    this.style.transform = 'rotate(0deg)';
                }, 300);
            });
        }
    }
    
    /**
     * Initialize language preference
     */
    function initLanguage() {
        const savedLang = localStorage.getItem(LANG_KEY) || 'en';
        setLanguage(savedLang);
    }
    
    /**
     * Set the language
     */
    function setLanguage(lang) {
        document.documentElement.setAttribute('lang', lang);
        document.documentElement.setAttribute('dir', lang === 'fa' ? 'rtl' : 'ltr');
        localStorage.setItem(LANG_KEY, lang);
        updateLanguageButton(lang);
    }
    
    /**
     * Update language toggle button
     */
    function updateLanguageButton(lang) {
        const langToggle = document.getElementById('lang-toggle');
        if (langToggle) {
            langToggle.textContent = lang === 'fa' ? 'EN' : 'FA';
        }
    }
    
    /**
     * Setup language toggle button
     */
    function setupLanguageToggle() {
        const langToggle = document.getElementById('lang-toggle');
        
        if (langToggle) {
            langToggle.addEventListener('click', function() {
                const currentLang = document.documentElement.getAttribute('lang');
                const newLang = currentLang === 'fa' ? 'en' : 'fa';
                setLanguage(newLang);
                
                // Note: Full RTL/LTR support would require duplicating content
                // For now, this just sets the direction for future enhancement
                console.log('Language toggled to:', newLang);
                
                // You could show a notification here
                showNotification('Language preference saved. Full translation coming soon!');
            });
        }
    }
    
    /**
     * Show a simple notification
     */
    function showNotification(message) {
        // Check if notification already exists
        let notification = document.querySelector('.theme-notification');
        
        if (!notification) {
            notification = document.createElement('div');
            notification.className = 'theme-notification';
            notification.style.cssText = `
                position: fixed;
                bottom: 20px;
                right: 20px;
                background: var(--accent-color);
                color: white;
                padding: 1rem 1.5rem;
                border-radius: var(--border-radius);
                box-shadow: 0 4px 12px var(--shadow-medium);
                z-index: 10000;
                font-family: var(--font-mono);
                font-size: 0.9rem;
                animation: slideIn 0.3s ease-out;
            `;
            document.body.appendChild(notification);
        }
        
        notification.textContent = message;
        notification.style.display = 'block';
        
        // Auto-hide after 3 seconds
        setTimeout(() => {
            notification.style.animation = 'slideOut 0.3s ease-in';
            setTimeout(() => {
                notification.style.display = 'none';
            }, 300);
        }, 3000);
    }
    
    // Add CSS animations for notifications
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideIn {
            from {
                transform: translateX(400px);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        
        @keyframes slideOut {
            from {
                transform: translateX(0);
                opacity: 1;
            }
            to {
                transform: translateX(400px);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);
    
    // Listen for system theme changes
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', (e) => {
        // Only update if user hasn't manually set a preference
        if (!localStorage.getItem(THEME_KEY)) {
            setTheme(e.matches ? 'dark' : 'light');
        }
    });
    
})();

