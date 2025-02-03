import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
import bcrypt

# Get the absolute path of the backend directory
base_dir = os.path.abspath(os.path.dirname(__file__))

# Define the absolute path to the frontend directory
frontend_path = os.path.join(base_dir, "../frontend")

# Initialize Flask app with correct paths
app = Flask(
    __name__,
    template_folder=frontend_path,  # Directly points to the frontend folder for HTML files
    static_folder=os.path.join(frontend_path, "static")  # Points to frontend/static for assets
)

# MySQL connection string format:
# 'mysql://username:password@hostname/database_name'
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:bbu%25%263786bvi%40@localhost:3306/inventory'
app.config['SECRET_KEY'] = 'your_secret_key'  # Change to a strong, unique key
db = SQLAlchemy(app)

class User(db.Model):
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def __init__(self, name, email, password):
        self.name = name
        self.email = email
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')   

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))

with app.app_context():
    db.create_all()

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        if not email or not password:
            flash('Email and password are required', 'danger')
            return redirect(url_for('login'))
        
        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            session['user_id'] = user.user_id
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

if __name__ == "__main__":
    print("Template folder:", os.path.abspath(app.template_folder))
    app.run(debug=True)