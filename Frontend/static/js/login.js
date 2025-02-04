// Wait until the HTML document (page) is fully loaded
document.addEventListener('DOMContentLoaded', function() {
    // Select the login form by its id
    const loginForm = document.getElementById('login-form');
  
    // Attach an event listener to intercept the form submission
    loginForm.addEventListener('submit', function(event) {
      event.preventDefault(); // Stop the form from submitting the usual way
  
      // Get the values from the email and password fields
      const email = loginForm.querySelector('input[name="email"]').value;
      const password = loginForm.querySelector('input[name="password"]').value;
  
      // Use fetch (a built-in function to make HTTP requests) to send the login data
      fetch('/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'  // Tell the server we're sending JSON data
        },
        body: JSON.stringify({ email: email, password: password })  // Convert data into JSON (a text format for data)
      })
      .then(response => response.json())  // Convert the server response into a JavaScript object
      .then(data => {
        if (data.success) {
          // If login is successful, redirect to the home page
          window.location.href = '/home';
        } else {
          // If there is an error, display it (you could also insert it into the HTML)
          alert(data.error);
        }
      })
      .catch(error => {
        // Log any error that occurred during the fetch
        console.error('Error:', error);
        alert('An error occurred. Please try again.');
      });
    });
  });
  