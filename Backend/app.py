import os
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
import bcrypt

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

class Items(db.Model):
    __tablename__ = 'items'
    item_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    item_name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(100), nullable=True)  # only category is nullable
    quantity = db.Column(db.Integer, nullable=False)
    unit_price = db.Column(db.String(50), nullable=False)

    def __init__(self, item_name, category, quantity, unit_price):
        self.item_name = item_name
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price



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

if __name__ == "__main__":
    print("Template folder:", os.path.abspath(app.template_folder))
    app.run(debug=True)
