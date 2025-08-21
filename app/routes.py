# app/routes.py
from app import app
from flask import render_template

# Route untuk halaman utama
@app.route('/')
def index():
    return render_template('index.html')

# Route untuk halaman dashboard admin
@app.route('/admin')
def admin_dashboard():
    return render_template('admin_dashboard.html')
