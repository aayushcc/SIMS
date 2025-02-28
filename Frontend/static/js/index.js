
document.addEventListener("DOMContentLoaded", function () {
  fetchInventory();
  fetchSuppliers();

  const form = document.getElementById("addForm");
  if (!form.hasEventListener) {
      form.addEventListener("submit", addItem);
      form.hasEventListener = true; // Prevent multiple listeners
  }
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
  if (!tableBody) {
      console.error("Error: No <tbody> found in the document.");
      return;
  }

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

// Search inventory function
function searchInventory() {
  const input = document.getElementById("search").value.toLowerCase();
  const rows = document.querySelectorAll("tbody tr");

  rows.forEach(row => {
      const text = row.innerText.toLowerCase();
      row.style.display = text.includes(input) ? "" : "none";
  });
}

function addItem(event) {
  event.preventDefault(); // Prevent form from reloading

  const supplierValue = document.getElementById("supplierInput").value;
  const supplierId = supplierValue.split(" - ")[0]; // Extract only the supplier ID

  const itemData = {
      name: document.getElementById("itemName").value,
      category: document.getElementById("itemCategory").value,
      quantity: parseInt(document.getElementById("itemQuantity").value),
      unit_price: parseFloat(document.getElementById("unitPrice").value),
      department: document.getElementById("departmentInput").value, // Fixed
      received_date: document.getElementById("receivedDate").value,
      remarks: document.getElementById("remarks").value,
      supplier: supplierId // Store only the supplier ID
  };

  fetch("/api/update", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(itemData)
  })
  .then(response => response.json())
  .then(data => {
      alert(data.message); // S how success message
      document.getElementById("addForm").reset(); // Clear form after submission
  })
  .catch(error => {
    console.error("Error:", error);
});
}

function fetchSuppliers() {
  fetch('/get_suppliers')
      .then(response => response.json())
      .then(suppliers => {
          const dataList = document.getElementById('supplierList');
          dataList.innerHTML = ''; // Clear previous options

          suppliers.forEach(supplier => {
              const option = document.createElement('option');
              option.value = `${supplier.supplier_id} - ${supplier.supplier_name}`;
              dataList.appendChild(option);
          });
      })
      .catch(error => console.error('Error fetching suppliers:', error));
}

// Validate supplier input
document.getElementById('supplierInput').addEventListener('blur', function () {
  const inputField = document.getElementById('supplierInput');
  const dataList = document.getElementById('supplierList');
  const validOptions = Array.from(dataList.options).map(option => option.value);

  if (!validOptions.includes(inputField.value)) {
      alert("Please select a valid supplier from the list.");
      inputField.value = ""; // Clear input if invalid
  }
});
