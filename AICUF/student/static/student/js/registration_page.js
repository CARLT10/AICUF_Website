document.addEventListener("DOMContentLoaded", function () {
    console.log("JavaScript loaded!");

    // Dropdown & Hamburger Menu
    const dropdownButton = document.querySelector('.dropbtn');
    const hamburger = document.getElementById('hamburger');
    const menu = document.getElementById('menu');

    if (dropdownButton) {
        dropdownButton.addEventListener('click', (e) => {
            e.target.nextElementSibling.classList.toggle('show');
        });
    } else {
        console.warn("Dropdown button not found!");   
    }

    if (hamburger && menu) {
        hamburger.addEventListener('click', () => {
            menu.classList.toggle('show');
            hamburger.classList.toggle('active');
        });
    } else {
        console.warn("Hamburger menu elements not found!");
    }

    window.addEventListener('click', (e) => {
        if (!e.target.closest('.dropdown')) {
            document.querySelectorAll('.dropdown-content').forEach(dropdown => {
                dropdown.classList.remove('show');
            });
        }
    });  

    // Form validation
    const registerNumberInput = document.getElementById('registernumber');
    const passwordInput = document.getElementById('password');
    const errorMessage = document.getElementById('error-message');
    const signUpForm = document.getElementById('registration-form');

    function validateRegisterNumber(registerNumber) {
        const regex = /^(?=.*[A-Z])(?=.*\d)[A-Z0-9]+$/; // Ensures at least one letter & one number
        return regex.test(registerNumber);
    }

    registerNumberInput.addEventListener('input', function () {
        if (!validateRegisterNumber(registerNumberInput.value)) {
            errorMessage.textContent = "Register number must contain both uppercase letters and numbers.";
            errorMessage.style.color = "red";
            errorMessage.style.display = "inline";
        } else {
            errorMessage.style.display = "none";
        }
    });

    function validatePassword(password) {
        return {
            isLengthValid: password.length >= 8,
            hasUppercase: /[A-Z]/.test(password),
            hasLowercase: /[a-z]/.test(password),
            hasSpecialChar: /[!@#$%^&*()_+\-=[\]{};':"\\|,.<>\/?]/.test(password),
            hasNumber: /\d/.test(password),
        };
    }

    function updatePasswordRequirements(password) {
        const validation = validatePassword(password);

        document.getElementById('password-length').style.color = validation.isLengthValid ? 'green' : 'red';
        document.getElementById('password-uppercase').style.color = validation.hasUppercase ? 'green' : 'red';
        document.getElementById('password-lowercase').style.color = validation.hasLowercase ? 'green' : 'red';
        document.getElementById('password-special-char').style.color = validation.hasSpecialChar ? 'green' : 'red';
        document.getElementById('password-number').style.color = validation.hasNumber ? 'green' : 'red';
    }

    function isPasswordValid(password) {
        const validation = validatePassword(password);
        return validation.isLengthValid && validation.hasUppercase && validation.hasLowercase && validation.hasSpecialChar && validation.hasNumber;
    }

    passwordInput.addEventListener('input', function () {
        updatePasswordRequirements(passwordInput.value);
    });

    signUpForm.addEventListener('submit', function (event) {
        const registerNumber = registerNumberInput.value;
        const password = passwordInput.value;

        if (!validateRegisterNumber(registerNumber)) {
            errorMessage.style.display = 'inline';
            event.preventDefault();
            alert('Register number must contain both uppercase letters and numbers.');
            return;
        }

        if (!isPasswordValid(password)) {
            event.preventDefault();
            alert('Password does not meet all requirements.');
            return;
        }
    });

    // Alert message check
    if (typeof alertMessage !== "undefined" && alertMessage.trim() !== "") {
        alert(alertMessage);
    }
})


 //js to show password
 function togglePasswordVisibility() {
    const passwordInput = document.getElementById("password");
    const showPasswordCheckbox = document.getElementById("showPassword");

    passwordInput.type = showPasswordCheckbox.checked ? "text" : "password";
}