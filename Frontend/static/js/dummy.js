// JavaScript for Inventory Management System

// Sample inventory data (this would normally come from a backend API or database)
const inventoryData = [
    { name: "Resistor", category: "Electronics", quantity: 200, status: "Available" },
    { name: "Capacitor", category: "Electronics", quantity: 120, status: "Available" },
    { name: "Transformer", category: "Electrical", quantity: 15, status: "Low Stock" },
    { name: "Drill Machine", category: "Tools", quantity: 5, status: "Out of Stock" },
];

// Function to populate inventory table
function populateInventoryTable() {
    const tableBody = document.querySelector("#inventory table tbody");

    inventoryData.forEach(item => {
        const row = document.createElement("tr");

        const nameCell = document.createElement("td");
        nameCell.textContent = item.name;
        row.appendChild(nameCell);

        const categoryCell = document.createElement("td");
        categoryCell.textContent = item.category;
        row.appendChild(categoryCell);

        const quantityCell = document.createElement("td");
        quantityCell.textContent = item.quantity;
        row.appendChild(quantityCell);

        const statusCell = document.createElement("td");
        statusCell.textContent = item.status;
        row.appendChild(statusCell);

        tableBody.appendChild(row);
    });
}

// Run the function to populate the table on page load
window.onload = function() {
    populateInventoryTable();
    showSection('home'); // Show 'home' section by default
};

// Function to toggle the visibility of sections based on the clicked navbar item
function showSection(sectionId) {
    const sections = document.querySelectorAll('section');
    sections.forEach(section => {
        if (section.id === sectionId) {
            section.classList.add('active');
        } else {
            section.classList.remove('active');
        }
    });
}

 // Add Item Function
 function addItem(event) {
    event.preventDefault(); // Prevent form submission
    const name = document.getElementById('itemName').value;
    const category = document.getElementById('itemCategory').value;
    const quantity = document.getElementById('itemQuantity').value;

    // Simulate a backend API call (replace this with your actual database logic)
    console.log(`Adding Item: Name=${name}, Category=${category}, Quantity=${quantity}`);
    alert('Item added successfully!');
    event.target.reset(); // Reset the form
}

// Remove Item Function
function removeItem(event) {
    event.preventDefault(); // Prevent form submission
    const name = document.getElementById('removeItemName').value;

    // Simulate a backend API call (replace this with your actual database logic)
    console.log(`Removing Item: Name=${name}`);
    alert('Item removed successfully!');
    event.target.reset(); // Reset the form
}