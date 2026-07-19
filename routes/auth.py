from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user_model import UserModel
from utils.security import SecurityUtils

# Create an authentication blueprint
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Basic Validation
        if not username or not email or not password:
            flash("All fields are required!", "error")
            return redirect(url_for('auth.register'))
            
        # Check if user already exists
        if UserModel.find_by_email(email):
            flash("Email address already registered!", "error")
            return redirect(url_for('auth.register'))
            
        # Hash the password and save to database
        hashed_password = SecurityUtils.hash_password(password)
        user_id = UserModel.create_user(username, email, hashed_password)
        
        if user_id:
            flash("Registration successful! Please login.", "success")
            return redirect(url_for('auth.login'))
        else:
            flash("Something went wrong. Please try again.", "error")
            
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Find user by email
        user = UserModel.find_by_email(email)
        
        # Verify user exists and password matches the hash
        if user and SecurityUtils.verify_password(password, user['password_hash']):
            # Store user info in the Flask session cookie
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash(f"Welcome back, {user['username']}!", "success")
            return redirect(url_for('dashboard')) # We will create this route next
        else:
            flash("Invalid email or password!", "error")
            return redirect(url_for('auth.login'))
            
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    # Clear the session data to log out the user
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for('auth.login'))