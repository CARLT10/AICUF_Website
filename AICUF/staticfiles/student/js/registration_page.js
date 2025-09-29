  // javascript for dropdown and announcement
  const dropdownButton = document.querySelector('.dropbtn');
  const hamburger = document.getElementById('hamburger');
  const menu = document.getElementById('menu');


  dropdownButton.addEventListener('click', (e) => {
      e.target.nextElementSibling.classList.toggle('show');
  });


  hamburger.addEventListener('click', () => {
      menu.classList.toggle('show');
      hamburger.classList.toggle('active');
  });


  window.addEventListener('click', (e) => {
      if (!e.target.closest('.dropdown')) {
          document.querySelectorAll('.dropdown-content').forEach(dropdown => {
              dropdown.classList.remove('show');
          });
      }
  });

// javascript to navigate pages==>
function navigateTo(url) {
  window.location.href = url;
}


//code
document.addEventListener('DOMContentLoaded', function () {
    const registerNumberInput = document.getElementById('registernumber');
    const passwordInput = document.getElementById('password');
    const errorMessage = document.getElementById('error-message');
    const signUpForm = document.getElementById('registration-form');
  
    function validateRegisterNumber(registerNumber) {
        const regex = /^[A-Z0-9]+$/; // Only uppercase letters and numbers allowed
        return regex.test(registerNumber);
    }
  
    function validatePassword(password) {
        return {
            isLengthValid: password.length >= 8,
            hasUppercase: /[A-Z]/.test(password),
            hasLowercase: /[a-z]/.test(password),
            hasSpecialChar: /[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?]/.test(password),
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
  
    registerNumberInput.addEventListener('input', function () {
        if (!validateRegisterNumber(registerNumberInput.value)) {
            errorMessage.style.display = 'inline';
        } else {
            errorMessage.style.display = 'none';
        }
    });
  
    passwordInput.addEventListener('input', function () {
        updatePasswordRequirements(passwordInput.value);
    });
  
    signUpForm.addEventListener('submit', function (event) {
        const registerNumber = registerNumberInput.value;
        const password = passwordInput.value;
  
        if (!validateRegisterNumber(registerNumber)) {
            errorMessage.style.display = 'inline';
            event.preventDefault();
            alert('Register number must contain only uppercase letters and numbers.');
            return;
        }
  
        if (!isPasswordValid(password)) {
            event.preventDefault();
            alert('Password does not meet all requirements.');
            return;
        }
  
        // If all validations pass, allow the form to submit
        // alert('Form submitted successfully! Redirecting to the application page...');
    });
  });


  document.addEventListener('DOMContentLoaded', function () {
    if (alertMessage.trim() !== "") {
        alert(alertMessage);
    }
});
