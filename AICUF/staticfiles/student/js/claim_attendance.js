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

 // javascript to navigate to pages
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


//  integrating session missed
function updateSessions() {
  const checkedSessions = [];
  document.querySelectorAll('.hours input[type="checkbox"]:checked').forEach(checkbox => {
      checkedSessions.push(checkbox.id); // Collect IDs of checked boxes
  });
  document.getElementById('sessions_missed').value = checkedSessions.join(','); // Format as comma-separated string
}

document.getElementById("loadRequestsBtn").addEventListener("click", function () {
  // alert("✅ Load Requests button clicked!"); 
  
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