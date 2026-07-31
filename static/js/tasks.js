document.addEventListener('DOMContentLoaded', () => {
    // Find all flash message boxes
    const alerts = document.querySelectorAll('.rounded-lg');
    
    alerts.forEach(alert => {
        // Automatically hide the alert after 4 seconds
        setTimeout(() => {
            alert.style.transition = "opacity 0.5s ease";
            alert.style.opacity = "0";
            setTimeout(() => alert.remove(), 500);
        }, 400);
    });
});