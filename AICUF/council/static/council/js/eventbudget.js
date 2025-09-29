 document.addEventListener("DOMContentLoaded", function () {
            const tableBody = document.querySelector("#budget-table tbody");
            const addRowButton = document.getElementById("add-row");
            const totalAmountElement = document.getElementById("total-amount");
            const saveButton = document.getElementById("save-budget");


            function calculateTotal() {
                let total = 0;
                document.querySelectorAll(".amount").forEach((input) => {
                    total += parseFloat(input.value) || 0;
                });
                totalAmountElement.textContent = total.toFixed(2);
            }


            function addRow() {
                const newRow = tableBody.insertRow();
                const itemNo = tableBody.rows.length;
                newRow.innerHTML = `
            <td>${itemNo}</td>
            <td><input type="text" class="product"></td>
            <td><input type="number" class="quantity"></td>
            <td><input type="number" class="amount"></td>
            <td><button class="delete-btn">Delete</button></td>
        `;


                newRow.querySelector(".amount").addEventListener("input", calculateTotal);
                newRow.querySelector(".delete-btn").addEventListener("click", function () {
                    newRow.remove();
                    calculateTotal();
                });


                if (tableBody.rows.length > 4) {
                    document.querySelector(".table-container").classList.add("scrollable");
                }
            }


            addRowButton.addEventListener("click", addRow);


            saveButton.addEventListener("click", function () {
                const eventTitle = document.getElementById("event-title").value;
                const eventDate = document.getElementById("event-date").value;
                const eventMonth = document.getElementById("event-month").value;
                const totalAmount = totalAmountElement.textContent;


                const budgetItems = [];
                document.querySelectorAll("#budget-table tbody tr").forEach((row, index) => {
                    budgetItems.push({
                        item_no: index + 1,
                        product: row.querySelector(".product").value,
                        quantity: row.querySelector(".quantity").value,
                        amount: row.querySelector(".amount").value
                    });
                });


                fetch("", {
                    method: "POST",
                    headers: { "Content-Type": "application/json", "X-CSRFToken": getCSRFToken() },
                    body: JSON.stringify({
                        event_title: eventTitle,
                        event_date: eventDate,
                        event_month: eventMonth,
                        total_amount: totalAmount,
                        budget_items: budgetItems
                    })
                })
                    .then(response => response.json())
                    .then(data => {
                        if (data.message) {
                            alert(data.message);
                            window.location.href = data.redirect_url;  // Redirect after success
                        } else {
                            alert("Error: " + (data.error || "Something went wrong"));
                        }
                    })
                    .catch(error => console.error("Error:", error));
            });


            function getCSRFToken() {
                return document.querySelector("[name=csrfmiddlewaretoken]").value;
            }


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
        });
