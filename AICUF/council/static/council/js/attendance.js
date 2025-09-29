document.addEventListener("DOMContentLoaded", function () {
    const tableBody = document.querySelector("#attendance-table tbody");
    const addRowButton = document.getElementById("add-row");
    const saveButton = document.getElementById("save-attendance");


    function addRow() {
        const newRow = tableBody.insertRow();
        newRow.innerHTML = `
            <td><input type="text" class="register-number"></td>
            <td><input type="text" class="name"></td>
            <td><button class="delete-btn">Delete</button></td>
        `;


        newRow.querySelector(".delete-btn").addEventListener("click", function () {
            newRow.remove();
        });
    }


    addRowButton.addEventListener("click", addRow);


    saveButton.addEventListener("click", function () {
        const eventName = document.getElementById("event-name").value;
        const eventDate = document.getElementById("event-date").value;
        const eventPlace = document.getElementById("event-place").value;


        const attendees = [];
        document.querySelectorAll("#attendance-table tbody tr").forEach((row) => {
            attendees.push({
                register_number: row.querySelector(".register-number").value,
                name: row.querySelector(".name").value
            });
        });


        fetch("", {
            method: "POST",
            headers: { "Content-Type": "application/json", "X-CSRFToken": getCSRFToken() },
            body: JSON.stringify({
                event_name: eventName,
                event_date: eventDate,
                event_place: eventPlace,
                attendees: attendees
            })
        })
            .then(response => response.json())
            .then(data => {
                if (data.message) {
                    alert(data.message);
                    window.location.href = data.redirect_url;
                } else {
                    alert("Error: " + (data.error || "Something went wrong"));
                }
            })
            .catch(error => console.error("Error:", error));
    });


    function getCSRFToken() {
        return document.querySelector("[name=csrfmiddlewaretoken]").value;
    }
});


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


function getCSRFToken() {
    return document.querySelector("[name=csrfmiddlewaretoken]").value;
}



function toggleSidebar() {
    document.getElementById("sidebar").classList.toggle("show");
}