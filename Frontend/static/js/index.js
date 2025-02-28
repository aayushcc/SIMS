
document.addEventListener("DOMContentLoaded", function () {
  fetchInventory();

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




function predict(modelId) {
  const inputs = {
      used_time: parseFloat(document.getElementById(`used_time_${modelId}`).value),
      load_factor: parseFloat(document.getElementById(`load_factor_${modelId}`).value),
      ambient_temp: parseFloat(document.getElementById(`ambient_temp_${modelId}`).value)
  };

  fetch('/predict', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
          model_id: modelId,
          inputs: inputs
      })
  })
  .then(response => response.json())
  .then(data => {
      const resultDiv = document.getElementById(`result_${modelId}`);
      resultDiv.textContent = data.prediction || data.error;
      resultDiv.style.color = data.error ? 'red' : 'green';
  })
  .catch(error => console.error('Error:', error));
}