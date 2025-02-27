import os
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
import bcrypt
import uuid

# Get the absolute path of the backend directory
base_dir = os.path.abspath(os.path.dirname(__file__))

# Define the absolute path to the frontend directory
frontend_path = os.path.join(base_dir, "../frontend")

# Initialize Flask app with correct paths
app = Flask(
    __name__,
    template_folder=frontend_path,  # Points to the folder containing your HTML files
    static_folder=os.path.join(frontend_path, "static")  # Points to frontend/static for assets
)

# MySQL connection string format: 'mysql://username:password@hostname/database_name'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:bbu%25%263786bvi%40@localhost:3306/inventory'
app.config['SECRET_KEY'] = 'your_secret_key'  # Change to a strong, unique key
db = SQLAlchemy(app)

class Users(db.Model):
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        # bcrypt.hashpw converts the password into a hashed (scrambled) version for security
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')   

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))



with app.app_context():
    db.create_all()

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Check if the request is from JavaScript (JSON) or a normal form submission
        if request.is_json:
            data = request.get_json()
            email = data.get('email')
            password = data.get('password')
            if not email or not password:
                return jsonify({'success': False, 'error': 'Email and password are required'})
            
            users = Users.query.filter_by(email=email).first()
            if users and users.check_password(password):
                session['user_id'] = users.user_id
                return jsonify({'success': True, 'message': 'Login successful'})
            else:
                return jsonify({'success': False, 'error': 'Invalid email or password'})
        else:
            # Handle normal form submission
            email = request.form.get('email')
            password = request.form.get('password')
            if not email or not password:
                flash('Email and password are required', 'danger')
                return redirect(url_for('login'))
            
            users = Users.query.filter_by(email=email).first()
            if users and users.check_password(password):
                session['user_id'] = users.user_id
                flash('Login successful!', 'success')
                return redirect(url_for('home'))
            else:
                flash('Invalid email or password', 'danger')
    return render_template("login.html")

@app.route('/home')
def home():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("index.html")

@app.route('/inventory')
def inventory():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("inventory.html")

# class Items(db.Model):
#     __tablename__ = 'items'
#     item_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
#     item_name = db.Column(db.String(100), nullable=False)
#     category = db.Column(db.String(100), nullable=True)  # only category is nullable
#     quantity = db.Column(db.Integer, nullable=False)
#     unit_price = db.Column(db.String(50), nullable=False)

#     def __init__(self, item_name, category, quantity, unit_price):
#         self.item_name = item_name
#         self.category = category
#         self.quantity = quantity
#         self.unit_price = unit_price



@app.route('/api/inventory')
def api_inventory():
    if 'user_id' not in session:
        return jsonify({'success': False, 'error': 'Unauthorized'})

    inventory_items = Items.query.all()  # Using the correct table model
    inventory_data = [{
        'item_name': item.item_name,
        'category': item.category,
        'quantity': item.quantity,
        'unit_price': item.unit_price
    } for item in inventory_items]

    return jsonify({'success': True, 'inventory': inventory_data})


@app.route('/report')
def report():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("report.html")

@app.route('/update')
def update():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template("update.html")

# Define the Items table
class Items(db.Model):
    item_id = db.Column(db.String(8), primary_key=True)
    item_name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50), nullable=True)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    department_name = db.Column(db.String(50), nullable=False)
    supplier_id = db.Column(db.String(8), nullable=False)

# Define the Supplier table
class Supplier(db.Model):
    __tablename__ = 'suppliers' 
    supplier_id = db.Column(db.Integer, primary_key=True)
    supplier_name = db.Column(db.String(100), nullable=False)
    contact_info = db.Column(db.String(255), nullable=True)

# Define the StoreReceipt table
class StoreReceipt(db.Model):
    receipt_id = db.Column(db.String(8), primary_key=True)
    item_id = db.Column(db.String(8), db.ForeignKey('items.item_id'), nullable=False)
    supplier_id = db.Column(db.String(8), db.ForeignKey('supplier.supplier_id'), nullable=False)
    quantity_received = db.Column(db.Integer, nullable=False)
    received_date = db.Column(db.String(20), nullable=False)
    remarks = db.Column(db.String(200), nullable=True)


@app.route('/get_suppliers')
def get_suppliers():
    # Query all suppliers from the database
    suppliers = Supplier.query.all()  # Use the correct model name
    
    # Convert each supplier object to a dictionary
    suppliers_list = [{"supplier_id": supplier.supplier_id, "supplier_name": supplier.supplier_name} for supplier in suppliers]
    
    return jsonify(suppliers_list)  # Return JSON response


# @app.route('/api/update', methods=['POST'])
# def api_update():
#     try:
#         data = request.get_json()

#         item_name = data["name"]
#         category = data["category"]
#         quantity = data["quantity"]
#         unit_price = data["unit_price"]
#         department_name = data["department"]
#         received_date = data["received_date"]
#         remarks = data["remarks"]

#         # Check if item exists
#         existing_item = Items.query.filter_by(item_name=item_name).first()

#         if existing_item:
#             # If item exists, update quantity and use its supplier_id
#             existing_item.quantity += quantity
#             supplier_id = existing_item.supplier_id  # Get existing supplier_id
#             db.session.commit()
#             item_id = existing_item.item_id
#         else:
#             # If item is new, generate new IDs
#             item_id = str(uuid.uuid4())[:8]
#             supplier_id = str(uuid.uuid4())[:8]

#             new_item = Items(
#                 item_id=item_id,
#                 item_name=item_name,
#                 category=category,
#                 quantity=quantity,
#                 unit_price=unit_price,
#                 department_name=department_name,
#                 supplier_id=supplier_id
#             )
#             db.session.add(new_item)
#             db.session.commit()

#         # Insert into StoreReceipt including supplier_id
#         receipt_id = str(uuid.uuid4())[:8]

#         new_receipt = StoreReceipt(
#             receipt_id=receipt_id,
#             item_id=item_id,
#             supplier_id=supplier_id,  # Now we include supplier_id here!
#             quantity_received=quantity,
#             received_date=received_date,
#             remarks=remarks
#         )
#         db.session.add(new_receipt)
#         db.session.commit()

#         return jsonify({"message": "Item added successfully!"})

#     except Exception as e:
#         return jsonify({"error": str(e)})


if __name__ == "__main__":
    print("Template folder:", os.path.abspath(app.template_folder))
    app.run(debug=True)
