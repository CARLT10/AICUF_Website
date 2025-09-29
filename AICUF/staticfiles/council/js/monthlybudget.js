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




        // javascript for navigation of pages
        function navigateTo(url) {
            window.location.href = url;
        }




        window.addEventListener("click", function (e) {
            if (!e.target.closest(".side_options") && !e.target.closest(".hamburger-sidebar")) {
                document.getElementById("sidebar").classList.remove("show");
            }
        });