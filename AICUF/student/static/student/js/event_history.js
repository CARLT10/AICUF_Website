      // Script for header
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

      // javascript
      function navigateTo(url) {
        window.location.href = url;
      }

      function toggleSidebar() {
        document.getElementById("sidebar").classList.toggle("show");
      }

      window.addEventListener("click", function (e) {
        if (!e.target.closest(".side_options") && !e.target.closest(".hamburger-sidebar")) {
          document.getElementById("sidebar").classList.remove("show");
        }
      });

      // js for logout
      (function () {
        if (window.history.replaceState) {
          window.history.replaceState(null, null, window.location.href);
        }
      })();

      // js for disabling about page when inside about
    //   document.addEventListener("DOMContentLoaded", function() {
    //     const aboutLink = document.querySelector('a[href="/About/aboutpage.html"]');
    //     if (aboutLink) {
    //         aboutLink.addEventListener('click', function(event) {
    //             event.preventDefault();
    //             alert('This link is currently disabled.');
    //         });
    //     }
    // });
    
