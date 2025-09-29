document.getElementById('new_password').addEventListener('input', function () {
    const password = this.value;
    const strengthMessage = document.getElementById('password-strength');

    const strongPassword = /^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[!@#$%^&*(),.?":{}|<>]).{8,}$/;

    if (strongPassword.test(password)) {
        strengthMessage.textContent = "✅ Strong password";
        strengthMessage.style.color = "green";
    } else {
        strengthMessage.textContent = "❗ Password must be at least 8 characters long, include uppercase, lowercase, a number, and a special character.";
        strengthMessage.style.color = "red";
    }
});
