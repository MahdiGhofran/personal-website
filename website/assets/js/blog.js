/**
 * Blog Filtering and Management
 * Handles blog post filtering by category
 */

(function() {
    'use strict';
    
    document.addEventListener('DOMContentLoaded', function() {
        setupBlogFilters();
    });
    
    /**
     * Setup blog post filtering
     */
    function setupBlogFilters() {
        const filterButtons = document.querySelectorAll('.filter-btn');
        const blogPosts = document.querySelectorAll('.blog-post-card');
        
        if (filterButtons.length === 0 || blogPosts.length === 0) {
            return;
        }
        
        filterButtons.forEach(button => {
            button.addEventListener('click', function() {
                const filter = this.getAttribute('data-filter');
                
                // Update active button
                filterButtons.forEach(btn => btn.classList.remove('active'));
                this.classList.add('active');
                
                // Filter posts
                filterPosts(filter, blogPosts);
            });
        });
    }
    
    /**
     * Filter blog posts by category
     */
    function filterPosts(filter, posts) {
        posts.forEach(post => {
            const categories = post.getAttribute('data-categories');
            
            if (filter === 'all') {
                // Show all posts
                showPost(post);
            } else {
                // Show only matching posts
                if (categories && categories.includes(filter)) {
                    showPost(post);
                } else {
                    hidePost(post);
                }
            }
        });
    }
    
    /**
     * Show a post with animation
     */
    function showPost(post) {
        post.style.display = 'block';
        setTimeout(() => {
            post.style.opacity = '1';
            post.style.transform = 'translateY(0)';
        }, 10);
    }
    
    /**
     * Hide a post with animation
     */
    function hidePost(post) {
        post.style.opacity = '0';
        post.style.transform = 'translateY(-10px)';
        setTimeout(() => {
            post.style.display = 'none';
        }, 300);
    }
    
    // Add CSS for smooth transitions
    const style = document.createElement('style');
    style.textContent = `
        .blog-post-card {
            transition: opacity 0.3s ease, transform 0.3s ease;
        }
    `;
    document.head.appendChild(style);
    
})();

