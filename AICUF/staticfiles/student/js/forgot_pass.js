// Function to validate email format
function validateEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/; // Basic email regex
    return regex.test(email);
}

// Handle form submission
document.getElementById('forgotPasswordForm').addEventListener('submit', function (event) {
    event.preventDefault(); // Prevent the form from submitting

    const emailInput = document.getElementById('email');
    const messageDiv = document.getElementById('message');

    // Clear previous messages
    messageDiv.textContent = '';
    messageDiv.classList.remove('success');

    // Validate email
    if (!emailInput.value) {
        messageDiv.textContent = 'Please enter your email address.';
    } else if (!validateEmail(emailInput.value)) {
        messageDiv.textContent = 'Please enter a valid email address.';
    } else {
        // Simulate successful validation
        messageDiv.textContent = 'If your email exists, you\'ll receive a reset link.';
        messageDiv.classList.add('success');

        // Here, you can add code to send the email via an API or backend
        // Example: fetch('/send-reset-link', { method: 'POST', body: JSON.stringify({ email: emailInput.value }) });
    }
});