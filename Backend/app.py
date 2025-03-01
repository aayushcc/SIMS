import os
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
import bcrypt
import joblib


# Get the absolute path of the backend directory
base_dir = os.path.abspath(os.path.dirname(__file__))

# Define the absolute path to the frontend directory
frontend_path = os.path.join(base_dir, "../frontend")

# Initialize Flask app with correct paths
app = Flask(
    __name__,
    template_folder=frontend_path,  # Points to the folder containing your HTML files
    static_folder=os.path.join(frontend_path, "static"), # Points to frontend/static for assets
)

models_folder = os.path.join(frontend_path, "models")

# MySQL connection string format: 'mysql://username:password@hostname/database_name'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:bbu%25%263786bvi%40@localhost:3306/inventory'
app.config['SECRET_KEY'] = 'your_secret_key'  # Change to a strong, unique key
db = SQLAlchemy(app)

class Items(db.Model):
    item_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    item_name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(50), nullable=True)
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    department_name = db.Column(db.String(50), nullable=False)
    
class Supplier(db.Model):
    __tablename__ = 'suppliers'
    supplier_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    supplier_name = db.Column(db.String(100), nullable=False)
    contact_info = db.Column(db.String(255), nullable=True)

class StoreReceipt(db.Model):
    receipt_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    item_id = db.Column(db.Integer, db.ForeignKey('items.item_id'), nullable=False)
    supplier_id = db.Column(db.Integer, db.ForeignKey('suppliers.supplier_id'), nullable=False)
    quantity_received = db.Column(db.Integer, nullable=False)
    received_date = db.Column(db.String(20), nullable=False)
    remarks = db.Column(db.String(200), nullable=True)

class Itemhistory(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    item_name = db.Column(db.String(100), unique=True, nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    closed_date = db.Column(db.String(20), nullable=False)
    remarks = db.Column(db.String(200), nullable=True)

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

@app.route('/get_suppliers')
def get_suppliers():
    # Query all suppliers from the database
    suppliers = Supplier.query.all()  # Use the correct model name
    
    # Convert each supplier object to a dictionary
    suppliers_list = [{"supplier_id": supplier.supplier_id, "supplier_name": supplier.supplier_name} for supplier in suppliers]
    
    return jsonify(suppliers_list)  # Return JSON response


@app.route('/api/update', methods=['POST'])
def api_update():
    try:
        data = request.get_json()

        item_name = data.get("name")
        category = data.get("category")
        quantity = int(data.get("quantity", 0))
        unit_price = float(data.get("unit_price", 0))
        department_name = data.get("department")
        received_date = data.get("received_date")
        remarks = data.get("remarks")
        supplier_id = int(data.get("supplier", 0))

        # Check if item already exists in the same category
        existing_item = Items.query.filter_by(item_name=item_name, category=category).first()

        if existing_item:
            # Update existing item's quantity
            existing_item.quantity += quantity
            item_id = existing_item.item_id
        else:
            # Insert new item
            new_item = Items(
                item_name=item_name,
                category=category,
                quantity=quantity,
                unit_price=unit_price,
                department_name=department_name,
        )
            db.session.add(new_item)
            db.session.flush()  # Commit right away
            item_id = new_item.item_id  # Retrieve the auto-generated ID

        # Insert into StoreReceipt only once after item insertion/update
        new_receipt = StoreReceipt(
            item_id=item_id,
            supplier_id=supplier_id,
            quantity_received=quantity,
            received_date=received_date,
            remarks=remarks
        )
        db.session.add(new_receipt)
        db.session.commit()  # Commit after adding receipt

        return jsonify({"message": "Item added/updated successfully!"})

    except Exception as e:
        db.session.rollback()  # Rollback in case of failure
        return jsonify({"error": str(e)}), 400
    
@app.route('/api/update1', methods=['POST'])
def api_update1():
    try:
        data = request.get_json()

        item_name = data.get("name")
        quantity = int(data.get("quantity", 0))
        closed_date = data.get("closed_date")
        remarks = data.get("remarks")

        # Check if item exists in "items" table
        existing_item = Items.query.filter_by(item_name=item_name).first()

        if not existing_item:
            return jsonify({"error": "Item not found!"}), 404

        item_id = existing_item.item_id

        # Check if the quantity to be subtracted is valid
        if existing_item.quantity < quantity:
            return jsonify({"error": "Not enough stock available!"}), 400

        # Subtract the quantity
        existing_item.quantity -= quantity

        # Insert into item_history table
        new_history = Itemhistory(
            item_name=item_name,
            closed_date=closed_date,
            quantity=quantity,
            remarks=remarks
        )
        db.session.add(new_history)

        # If quantity becomes zero, remove item from "items" table
        if existing_item.quantity == 0:
            db.session.delete(existing_item)

        # Commit all changes
        db.session.commit()

        return jsonify({"message": "Item updated and recorded successfully!"})

    except Exception as e:
        db.session.rollback()  # Rollback in case of failure
        return jsonify({"error": str(e)}), 400

    

models = {
    1: joblib.load(os.path.join(models_folder, 'model1.pkl')),
    2: joblib.load(os.path.join(models_folder, 'model2.pkl')),
    3: joblib.load(os.path.join(models_folder, 'model3.pkl')),
    4: joblib.load(os.path.join(models_folder, 'model4.pkl'))
}

def compute_operating_parameter(used_time, load_factor, ambient_temp):
    return (used_time / 1000) * (load_factor / 100) * (ambient_temp + 273.15)


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        model_id = int(data['model_id'])
        inputs = data['inputs']

        op = compute_operating_parameter(
            inputs['used_time'],
            inputs['load_factor'],
            inputs['ambient_temp']
        )

        prediction = models[model_id].predict([[op]])[0]
        return jsonify({'prediction': f'{prediction:.1f} hours'})

    except Exception as e:
        return jsonify({'error': str(e)}), 400


if __name__ == "__main__":
    print("Template folder:", os.path.abspath(app.template_folder))
    app.run(debug=True)
