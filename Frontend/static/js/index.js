// // JavaScript for Inventory Management System

// // Sample inventory data (this would normally come from a backend API or database)
// const inventoryData = [
//     { name: "Resistor", category: "Electronics", quantity: 200, status: "Available" },
//     { name: "Capacitor", category: "Electronics", quantity: 120, status: "Available" },
//     { name: "Transformer", category: "Electrical", quantity: 15, status: "Low Stock" },
//     { name: "Drill Machine", category: "Tools", quantity: 5, status: "Out of Stock" },
// ];

// // Function to populate inventory table
// function populateInventoryTable() {
//     const tableBody = document.querySelector("#inventory table tbody");

//     inventoryData.forEach(item => {
//         const row = document.createElement("tr");

//         const nameCell = document.createElement("td");
//         nameCell.textContent = item.name;
//         row.appendChild(nameCell);

//         const categoryCell = document.createElement("td");
//         categoryCell.textContent = item.category;
//         row.appendChild(categoryCell);

//         const quantityCell = document.createElement("td");
//         quantityCell.textContent = item.quantity;
//         row.appendChild(quantityCell);

//         const statusCell = document.createElement("td");
//         statusCell.textContent = item.status;
//         row.appendChild(statusCell);

//         tableBody.appendChild(row);
//     });
// }


// // Run the function to populate the table on page load
// window.onload = function() {
//     populateInventoryTable();
//     showSection('home'); // Show 'home' section by default
// };

// // Function to toggle the visibility of sections based on the clicked navbar item
// function showSection(sectionId) {
//     const sections = document.querySelectorAll('section');
//     sections.forEach(section => {
//         if (section.id === sectionId) {
//             section.classList.add('active');
//         } else {
//             section.classList.remove('active');
//         }
//     });
// }

// // Add Item Function
// function addItem(event) {
//     event.preventDefault(); // Prevent form submission
//     const name = document.getElementById('itemName').value;
//     const category = document.getElementById('itemCategory').value;
//     const quantity = document.getElementById('itemQuantity').value;

//     // Simulate a backend API call (replace this with your actual database logic)
//     console.log(`Adding Item: Name=${name}, Category=${category}, Quantity=${quantity}`);
//     alert('Item added successfully!');
//     event.target.reset(); // Reset the form
// }

// // Remove Item Function
// function removeItem(event) {
//     event.preventDefault(); // Prevent form submission
//     const name = document.getElementById('removeItemName').value;

//     // Simulate a backend API call (replace this with your actual database logic)
//     console.log(`Removing Item: Name=${name}`);
//     alert('Item removed successfully!');
//     event.target.reset(); // Reset the form
// }

// Run when the DOM content is fully loaded
document.addEventListener('DOMContentLoaded', function() {
    // Show the home section by default
    showSection('home');
  });
  
  /**
   * Fetches inventory data from the backend and populates the inventory table.
   */
  function populateInventoryTable() {
    const tableBody = document.querySelector("#inventory table tbody");
    tableBody.innerHTML = ''; // Clear any existing rows
  
    fetch('/api/inventory')
      .then(response => {
        if (!response.ok) {
          throw new Error('Network response was not ok');
        }
        return response.json();
      })
      .then(data => {
        if (data.length === 0) {
          const row = document.createElement('tr');
          const cell = document.createElement('td');
          cell.colSpan = 4;
          cell.textContent = "No inventory items found.";
          row.appendChild(cell);
          tableBody.appendChild(row);
        } else {
          data.forEach(item => {
            const row = document.createElement("tr");
  
            // Use keys as returned by your backend: item_name, category, quantity, status
            const nameCell = document.createElement("td");
            nameCell.textContent = item.item_name;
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
      })
      .catch(error => {
        console.error("Error fetching inventory:", error);
        const row = document.createElement('tr');
        const cell = document.createElement('td');
        cell.colSpan = 4;
        cell.textContent = "Error loading inventory.";
        row.appendChild(cell);
        tableBody.appendChild(row);
      });
  }
  
  /**
   * Toggles visibility of sections based on the clicked navigation item.
   * Adds 'active' class to the visible section.
   */
  function showSection(sectionId) {
    const sections = document.querySelectorAll('section');
    sections.forEach(section => {
      if (section.id === sectionId) {
        section.classList.add('active');
        section.style.display = 'block';
      } else {
        section.classList.remove('active');
        section.style.display = 'none';
      }
    });
  }
  
  /**
   * Adds an inventory item.
   * Note: This is a placeholder. The backend POST endpoint for /api/inventory
   * must be implemented to actually add items.
   */
  function addItem(event) {
    event.preventDefault(); // Prevent the default form submission
    const name = document.getElementById('itemName').value;
    const category = document.getElementById('itemCategory').value;
    const quantity = document.getElementById('itemQuantity').value;
  
    // Simulate a backend API call (ensure you implement the POST method in app.py)
    fetch('/api/inventory', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        item_name: name,
        category: category,
        quantity: quantity,
        status: 'Available' // Default status when adding an item
      })
    })
      .then(response => {
        if (response.ok) {
          alert('Item added successfully!');
          populateInventoryTable(); // Refresh the table after adding an item
        } else {
          alert('Failed to add item.');
        }
      })
      .catch(error => {
        console.error("Error adding item:", error);
        alert('Error adding item.');
      });
  
    event.target.reset(); // Reset the form fields
  }
  
  /**
   * Removes an inventory item.
   * Note: This is a placeholder. The backend DELETE endpoint for /api/inventory
   * must be implemented to actually remove items.
   */
  function removeItem(event) {
    event.preventDefault(); // Prevent the default form submission
    const name = document.getElementById('removeItemName').value;
    const quantity = document.getElementById('removeQuantity').value;
  
    // Simulate a backend API call (ensure you implement the DELETE method in app.py)
    fetch('/api/inventory', {
      method: 'DELETE',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        item_name: name,
        quantity: quantity
      })
    })
      .then(response => {
        if (response.ok) {
          alert('Item removed successfully!');
          populateInventoryTable(); // Refresh the table after removal
        } else {
          alert('Failed to remove item.');
        }
      })
      .catch(error => {
        console.error("Error removing item:", error);
        alert('Error removing item.');
      });
  
    event.target.reset(); // Reset the form fields
  }
  