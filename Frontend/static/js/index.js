function fetchSuppliers() {
    fetch('/get_suppliers')
      .then(response => response.json())
      .then(suppliers => {
        const supplierSelect = document.getElementById('supplier-select');
        if (!supplierSelect) {
            console.error('Element with id "supplier-select" not found.');
            return;
        }

        // Optionally add a default option
        const defaultOption = document.createElement('option');
        defaultOption.text = 'Select a supplier';
        defaultOption.value = '';
        supplierSelect.appendChild(defaultOption);

        // Loop through each supplier and add an option element
        suppliers.forEach(supplier => {
          const option = document.createElement('option');
            option.value = supplier.supplier_id;      // Use the JSON key "supplier_id"
          option.text = supplier.supplier_name;       // Use the JSON key "supplier_name"
          supplierSelect.appendChild(option);
        });
      })
      .catch(error => console.error('Error fetching suppliers:', error));
}

document.addEventListener("DOMContentLoaded", function () {
    fetchInventory();
    fetchSuppliers();
});

function fetchInventory() {
    fetch("/api/inventory")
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
            <td>${item.unit_price}</td>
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

// Define the list of valid department options.
// Replace or modify these names if you have a different list.
const validOptions = [
    "Civil Engineering",
    "Department of Architecture",
    "Electronics and Computer Engineering",
    "Applied Sciences",
    "Mechanical Engineering",
    "Agricultural Engineering",
    "Electrical Engineering"
  ];
  
  // Get the input element by its new id. (Ensure it matches the id in your HTML)
  const inputField = document.getElementById('departmentInput');
  
  // Add an event listener that triggers when the input loses focus (when the user clicks away)
  inputField.addEventListener('blur', function() {
    // Check if the entered value is one of the valid options
    if (!validOptions.includes(inputField.value)) {
      // Show an alert if the input is not valid
      alert("Please select a valid option from the list.");
      // Clear the input field if the value is not valid
      inputField.value = "";
    }
  });
  
  function fetchSuppliers() {
    fetch('/get_suppliers')
      .then(response => response.json())
      .then(suppliers => {
        const supplierInput = document.getElementById('supplierInput');
        const dataList = document.getElementById('supplierList');

        // Clear previous options
        dataList.innerHTML = '';

        // Loop through each supplier and add an option element
        suppliers.forEach(supplier => {
          const option = document.createElement('option');
          option.value = `${supplier.supplier_id} - ${supplier.supplier_name}`; // Show both ID and name
          dataList.appendChild(option);
        });
      })
      .catch(error => console.error('Error fetching suppliers:', error));
}

// Validate input to ensure it matches a valid supplier
document.getElementById('supplierInput').addEventListener('blur', function () {
    const inputField = document.getElementById('supplierInput');
    const dataList = document.getElementById('supplierList');
    const validOptions = Array.from(dataList.options).map(option => option.value);

    if (!validOptions.includes(inputField.value)) {
        alert("Please select a valid supplier from the list.");
        inputField.value = ""; // Clear input if invalid
    }
});

// Call fetchSuppliers when the page loads
document.addEventListener("DOMContentLoaded", fetchSuppliers);

  



  document.addEventListener("DOMContentLoaded", function () {
    function addItem(event) {
        event.preventDefault(); // Prevent form from reloading

        // Capture form data
        const supplierValue = document.getElementById("supplier-select").value;
        const supplierId = supplierValue.split(" - ")[0]; // Extract only the supplier ID
        
        const itemData = {
            name: document.getElementById("itemName").value,
            category: document.getElementById("itemCategory").value,
            quantity: parseInt(document.getElementById("itemQuantity").value),
            unit_price: parseFloat(document.getElementById("unitPrice").value),
            department: document.getElementById("department").value,
            received_date: document.getElementById("receivedDate").value,
            remarks: document.getElementById("remarks").value,
            supplier: supplierId // Store only the supplier ID
        };
        

        // Send data to Flask backend
        fetch("/api/update", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(itemData)
        })
        .then(response => response.json())
        .then(data => {
            alert(data.message); // Show success message
            document.getElementById("addForm").reset(); // Clear form after submission
        })
        .catch(error => console.error("Error:", error));
    }

    // Attach function to the form
    document.getElementById("addForm").addEventListener("submit", addItem);
});
