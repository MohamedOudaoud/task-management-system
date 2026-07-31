document.addEventListener('DOMContentLoaded', () => {
    const registerForm = document.querySelector('form[action*="register"]');
    
    if (registerForm) {
        registerForm.addEventListener('submit', (e) => {
            const password = registerForm.querySelector('input[name="password"]').value;
            
            // Client-side rule: Minimum 6 characters for safety
            if (password.length < 6) {
                e.preventDefault(); // Stop form submission
                alert("🔒 Client Validation: Password must be at least 6 characters long.");
            }
        });
    }
});