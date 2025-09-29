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

        function filterEvents() {
            let input = document.getElementById("searchInput").value.toLowerCase();
            let events = document.querySelectorAll(".event-container");


            events.forEach(event => {
                let title = event.querySelector(".event-title").innerText.toLowerCase();
                event.style.display = title.includes(input) ? "block" : "none";
            });
        }


        function resetFilter() {
            document.getElementById("searchInput").value = "";
            filterEvents();
        }
