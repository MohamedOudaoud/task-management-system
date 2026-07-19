from flask import Flask, render_template, session, redirect, url_for
from routes.auth import auth_bp
import os

app = Flask(__name__)

# Set a secret key to sign session cookies securely
app.secret_key = 'taskflow_secret_key_for_development'

# Register the Authentication routes blueprint
app.register_blueprint(auth_bp)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    # Route guard: Protect the dashboard from unauthenticated users
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return f"Welcome to your Dashboard, {session['username']}! (Phase 4 will build this UI)"

if __name__ == '__main__':
    app.run(debug=True)