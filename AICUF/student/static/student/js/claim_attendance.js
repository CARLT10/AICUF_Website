document.addEventListener("DOMContentLoaded", function () {
  // ✅ Header dropdown toggle
  const dropdownButton = document.querySelector('.dropbtn');
  const hamburger = document.getElementById('hamburger');
  const menu = document.getElementById('menu');

  if (dropdownButton) {
    dropdownButton.addEventListener('click', (e) => {
      e.target.nextElementSibling.classList.toggle('show');
    });
  }

  if (hamburger) {
    hamburger.addEventListener('click', () => {
      menu.classList.toggle('show');
      hamburger.classList.toggle('active');
    });
  }

  window.addEventListener('click', (e) => {
    if (!e.target.closest('.dropdown')) {
      document.querySelectorAll('.dropdown-content').forEach(dropdown => {
        dropdown.classList.remove('show');
      });
    }
  });

  // ✅ Page navigation helper
  window.navigateTo = function (url) {
    window.location.href = url;
  };

  // ✅ Sidebar toggle
  window.toggleSidebar = function () {
    document.getElementById("sidebar").classList.toggle("show");
  };

  window.addEventListener("click", function (e) {
    if (!e.target.closest(".side_options") && !e.target.closest(".hamburger-sidebar")) {
      document.getElementById("sidebar").classList.remove("show");
    }
  });

  // ✅ Update sessions missed field from checkbox
  window.updateSessions = function () {
    const checkedSessions = [];
    document.querySelectorAll('.hours input[type="checkbox"]:checked').forEach(checkbox => {
      checkedSessions.push(checkbox.id);
    });
    document.getElementById('sessions_missed').value = checkedSessions.join(',');
  };

  // ✅ Load Attendance Requests Handler
  const loadBtn = document.getElementById("loadRequestsBtn");
  if (loadBtn) {
    loadBtn.addEventListener("click", function () {
      const url = this.getAttribute("data-url") + "?load_requests=True";
      console.log("🔄 Sending request to:", url);

      fetch(url)
        .then(response => {
          console.log("📥 Response status:", response.status);
          return response.json();
        })
        .then(data => {
          console.log("📋 Data received:", data);
          const container = document.getElementById("requestsContainer");
          container.innerHTML = "";

          if (data.length === 0) {
            container.innerHTML = "<p>No requests found.</p>";
          } else {
            data.forEach(request => {
              const requestDiv = document.createElement("div");
              requestDiv.innerHTML = `
                <p><strong>Event:</strong> ${request.event_name}</p>
                <p><strong>From:</strong> ${request.from_date}</p>
                <p><strong>To:</strong> ${request.to_date}</p>
                <p><strong>Sessions Missed:</strong> ${request.sessions_missed}</p>
                <p><strong>Status:</strong> ${request.status}</p>
                <hr>
              `;
              container.appendChild(requestDiv);
            });
          }
        })
        .catch(error => console.error("❌ Error loading requests:", error));
    });
  } else {
    console.warn("⚠️ loadRequestsBtn not found in DOM.");
  }
});
