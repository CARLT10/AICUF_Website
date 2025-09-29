document.addEventListener('DOMContentLoaded', () => {
    const dropdownButton = document.querySelector('.dropbtn');
    const hamburger = document.getElementById('hamburger');
    const menu = document.getElementById('menu');
    const sidebar = document.getElementById('sidebar');

    // Toggle dropdown menu
    if (dropdownButton) {
        dropdownButton.addEventListener('click', (e) => {
            e.stopPropagation(); // Prevent window click from immediately hiding the dropdown
            const dropdownContent = e.target.nextElementSibling;
            if (dropdownContent) {
                dropdownContent.classList.toggle('show');
            }
        });
    }

    // Toggle hamburger menu
    if (hamburger && menu) {
        hamburger.addEventListener('click', () => {
            menu.classList.toggle('show');
            hamburger.classList.toggle('active');
        });
    }

    // Close dropdowns if clicked outside
    window.addEventListener('click', (e) => {
        if (!e.target.closest('.dropdown')) {
            document.querySelectorAll('.dropdown-content').forEach(dropdown => {
                dropdown.classList.remove('show');
            });
        }
    });

    // Sidebar toggle
    window.toggleSidebar = function () {
        if (sidebar) {
            sidebar.classList.toggle("show");
        }
    };

    // Page navigation helper
    window.navigateTo = function (url) {
        window.location.href = url;
    };
});
