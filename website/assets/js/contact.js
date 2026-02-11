/**
 * Contact Form Handler
 * Manages form submission and validation
 */

(function() {
    'use strict';
    
    document.addEventListener('DOMContentLoaded', function() {
        setupContactForm();
    });
    
    /**
     * Setup contact form submission
     */
    function setupContactForm() {
        const form = document.getElementById('contact-form');
        
        if (!form) {
            return;
        }
        
        form.addEventListener('submit', handleFormSubmit);
    }
    
    /**
     * Handle form submission
     */
    async function handleFormSubmit(e) {
        e.preventDefault();
        
        const form = e.target;
        const submitBtn = document.getElementById('submit-btn');
        const statusDiv = document.getElementById('form-status');
        
        // API Endpoint - Update with your production URL
        const API_ENDPOINT = 'http://localhost:8000/api/contact';
        
        // Get form data
        const formData = {
            name: form.name.value.trim(),
            email: form.email.value.trim(),
            subject: form.subject.value.trim(),
            message: form.message.value.trim()
        };
        
        // Validate
        if (!validateForm(formData, statusDiv)) {
            return;
        }
        
        // Disable submit button
        submitBtn.disabled = true;
        submitBtn.textContent = 'Sending...';
        
        try {
            // Submit to backend API
            const response = await fetch(API_ENDPOINT, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            const result = await response.json();
            
            if (response.ok) {
                // Show success message
                showStatus(statusDiv, 'success', result.message || 'Thank you! Your message has been sent successfully.');
                // Reset form
                form.reset();
            } else if (response.status === 429) {
                throw new Error('429: Too many submissions. Please wait a few minutes before trying again.');
            } else {
                throw new Error(result.detail || 'Failed to send message');
            }
            
        } catch (error) {
            console.error('Form submission error:', error);
            let errorMessage = 'Sorry, there was an error sending your message. Please try again or email me directly.';
            
            // Handle rate limiting
            if (error.message && error.message.includes('429')) {
                errorMessage = 'Too many submissions. Please wait a few minutes before trying again.';
            }
            // Check if it's a network error
            else if (error.message.includes('Failed to fetch') || error.name === 'TypeError') {
                errorMessage = 'Unable to connect to the server. Please try again later or email me directly at mahdi.ghofran.dev@gmail.com';
            }
            
            showStatus(statusDiv, 'error', errorMessage);
        } finally {
            // Re-enable submit button
            submitBtn.disabled = false;
            submitBtn.textContent = 'Send Message';
        }
    }
    
    /**
     * Validate form data
     */
    function validateForm(data, statusDiv) {
        // Check for empty fields
        if (!data.name || !data.email || !data.subject || !data.message) {
            showStatus(statusDiv, 'error', 'Please fill in all required fields.');
            return false;
        }

        // Validate name length
        if (data.name.length < 2 || data.name.length > 100) {
            showStatus(statusDiv, 'error', 'Name must be between 2 and 100 characters.');
            return false;
        }

        // Validate subject length
        if (data.subject.length < 2 || data.subject.length > 200) {
            showStatus(statusDiv, 'error', 'Subject must be between 2 and 200 characters.');
            return false;
        }
        
        // Validate email format
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(data.email)) {
            showStatus(statusDiv, 'error', 'Please enter a valid email address.');
            return false;
        }
        
        // Check message length
        if (data.message.length < 10) {
            showStatus(statusDiv, 'error', 'Please provide a more detailed message (at least 10 characters).');
            return false;
        }

        if (data.message.length > 5000) {
            showStatus(statusDiv, 'error', 'Message must be at most 5000 characters.');
            return false;
        }
        
        return true;
    }
    
    /**
     * Show status message
     */
    function showStatus(element, type, message) {
        element.className = `form-status ${type}`;
        element.textContent = message;
        element.style.display = 'block';
        
        // Scroll to status message
        element.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
    
    /**
     * Simulate form submission (remove in production)
     */
    function simulateSubmission() {
        return new Promise(resolve => {
            setTimeout(resolve, 1500);
        });
    }
    
    /**
     * Setup real-time validation (optional enhancement)
     */
    function setupRealtimeValidation() {
        const inputs = document.querySelectorAll('#contact-form input, #contact-form textarea');
        
        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateField(this);
            });
        });
    }
    
    /**
     * Validate individual field
     */
    function validateField(field) {
        const value = field.value.trim();
        let isValid = true;
        let message = '';
        
        if (field.hasAttribute('required') && !value) {
            isValid = false;
            message = 'This field is required';
        } else if (field.type === 'email' && value) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(value)) {
                isValid = false;
                message = 'Please enter a valid email address';
            }
        }
        
        // Add visual feedback
        if (!isValid) {
            field.style.borderColor = 'var(--error-color, #dc3545)';
        } else {
            field.style.borderColor = 'var(--border-color)';
        }
        
        return isValid;
    }
    
})();

/**
 * SETUP INSTRUCTIONS:
 * 
 * To make this form functional, you need to set up a backend endpoint.
 * Here are the recommended options:
 * 
 * 1. FORMSPREE (Easiest):
 *    - Sign up at https://formspree.io/
 *    - Create a new form and get your form ID
 *    - Replace the fetch URL with: https://formspree.io/f/YOUR_FORM_ID
 * 
 * 2. NETLIFY FORMS (If hosting on Netlify):
 *    - Add data-netlify="true" to the form tag in contact.html
 *    - Add a hidden input: <input type="hidden" name="form-name" value="contact" />
 *    - Netlify will handle the rest automatically
 * 
 * 3. CUSTOM BACKEND:
 *    - Create an API endpoint (e.g., with FastAPI, Django, Node.js)
 *    - Update the fetch URL to point to your endpoint
 *    - Handle CORS if needed
 * 
 * 4. EMAIL SERVICE (e.g., EmailJS):
 *    - Sign up at https://www.emailjs.com/
 *    - Follow their integration guide
 *    - Replace the submission logic with EmailJS SDK
 */

