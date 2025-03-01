
document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("closingForm");
    if (!form.hasEventListener) {
        form.addEventListener("submit", closeItem);
        form.hasEventListener = true; // Prevent multiple listeners
    }
    });
    

function closeItem(event) {
   event.preventDefault(); // Prevent page refresh
   console.log("Closing item...");

   const itemData = {
    name: document.getElementById("itemName").value,
    quantity: parseInt(document.getElementById("itemQuantity").value),
    closed_date: document.getElementById("closeddata").value,  
   };

   // Validate inputs before sending request
   if (!itemData.name || isNaN(itemData.quantity) || !itemData.closed_date) {
      alert("Please fill all required fields correctly.");
      return;
   }

   fetch("/api/closing", {
       method: "POST",
       headers: { "Content-Type": "application/json" },
       body: JSON.stringify(itemData),
   })
   .then(response => {
    if (!response.ok) {
        return response.json().then(err => { throw new Error(err.error); });
    }
    return response.json();
    })
   .then(data => {
       alert(data.message);
       document.getElementById("closingForm").reset();
   })
   .catch(error => {
       console.error("Error:", error);
       alert("Error closing item: " + error.message);
   });
}