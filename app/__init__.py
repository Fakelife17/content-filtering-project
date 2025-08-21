from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO

# Inisialisasi Flask, SQLAlchemy, dan SocketIO
db = SQLAlchemy()
socketio = SocketIO()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///devices_and_traffic.db'  # Database SQLite
    app.config['SECRET_KEY'] = 'secret_key'  # Kunci rahasia untuk session
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Nonaktifkan fitur tracking
    db.init_app(app)
    socketio.init_app(app)

    # Register blueprint untuk routes
    from app.routes import main
    app.register_blueprint(main)

    return app
