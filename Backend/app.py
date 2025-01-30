import os
from flask import Flask, render_template, request, redirect, url_for, session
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


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SECRET_KEY'] = 'your_secret_key'  # Required for session management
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
    return render_template("login.html")

if __name__ == "__main__":
    print("Template folder:", os.path.abspath(app.template_folder))
    app.run(debug=True)