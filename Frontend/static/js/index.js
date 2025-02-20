document.addEventListener("DOMContentLoaded", function () {
    fetchInventory();
});

function fetchInventory() {
    fetch("/api/inventory")  // Ensure you create this route in Flask
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                populateTable(data.inventory);
            } else {
                console.error("Error fetching inventory:", data.error);
            }
        })
        .catch(error => console.error("Fetch error:", error));
}

function populateTable(inventory) {
    const tableBody = document.querySelector("tbody");
    tableBody.innerHTML = ""; // Clear previous entries

    inventory.forEach(item => {
        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${item.item_name}</td>
            <td>${item.category}</td>
            <td>${item.quantity}</td>
            <td>${item.status}</td>
        `;

        tableBody.appendChild(row);
    });
}

// Search Inventory Functionality
function searchInventory() {
    const input = document.getElementById("search").value.toLowerCase();
    const rows = document.querySelectorAll("tbody tr");

    rows.forEach(row => {
        const text = row.innerText.toLowerCase();
        row.style.display = text.includes(input) ? "" : "none";
    });
}