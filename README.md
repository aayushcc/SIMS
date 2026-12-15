# SIMS - Inventory Management System

SIMS is a web-based inventory management application designed for an engineering college environment. It provides a centralized platform for managing inventory records, tracking stock movements, maintaining supplier information, and estimating equipment lifetime using machine learning models.

## Features

### 1. User Authentication
- Login system with email and password authentication.
- Password hashing using bcrypt.
- Session-based access to application pages.

### 2. Inventory Management
- View available inventory items.
- Display item names, categories, quantities, and unit prices.
- Search inventory records.
- Retrieve inventory data dynamically from the database.

### 3. Stock Updates
- Add new inventory items.
- Update quantities of existing items.
- Associate received items with suppliers.
- Record received dates and additional remarks.
- Maintain stock receipt records.

### 4. Stock Closing
- Record quantities of items being issued or consumed.
- Automatically update available inventory quantities.
- Prevent stock deductions exceeding available quantities.
- Store closing records in the database.

### 5. Supplier Management
- Retrieve supplier information from the database.
- Select suppliers when recording incoming stock.



## Technology Stack

| Component | Technology |
|-----------|------------|
| Backend | Python, Flask |
| Database | MySQL |
| ORM | Flask-SQLAlchemy |
| Authentication | Flask Sessions, bcrypt |
| Frontend | HTML, CSS, JavaScript |
| Machine Learning | joblib |

## Project Structure

```text
SIMS/
│
├── Backend/
│   └── app.py
│
├── Frontend/
│   ├── models/
│   │   ├── model1.pkl
│   │   ├── model2.pkl
│   │   ├── model3.pkl
│   │   └── model4.pkl
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── images/
│   │   └── js/
│   │
│   ├── closing.html
│   ├── index.html
│   ├── inventory.html
│   ├── login.html
│   ├── report.html
│   ├── update.html
│
└── README.md
