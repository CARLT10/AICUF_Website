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
 // javascript to navigate pages
 function navigateTo(url) {
        window.location.href = url;
      }



  //js to show password
function togglePasswordVisibility() {
    const passwordInput = document.getElementById("password");
    const showPasswordCheckbox = document.getElementById("showPassword");

    passwordInput.type = showPasswordCheckbox.checked ? "text" : "password";
}

    
// script for alert box
// Automatically remove alerts after 5 seconds
setTimeout(() => {
    document.querySelectorAll('.custom-alert').forEach(alert => {
        alert.style.transition = "opacity 0.5s";
        alert.style.opacity = "0";
        setTimeout(() => alert.style.display = "none", 500);
    });
}, 5000);
    
