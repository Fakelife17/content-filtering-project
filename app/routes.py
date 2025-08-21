from flask import Blueprint, render_template
from flask_socketio import emit
from app import socketio
from app.monitor_devices import scan_network
from app.monitor_web_traffic import capture_http_traffic
import time

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')  # Mengembalikan halaman dashboard

# Background task untuk mengirim data perangkat setiap 5 detik
def send_device_data():
    while True:
        target_ip = "10.113.76.0/24"  # Jaringan Wi-Fi Anda
        devices = scan_network(target_ip)  # Mendapatkan daftar perangkat yang terhubung
        socketio.emit('update_devices', {'devices': devices})  # Kirim data perangkat ke frontend
        time.sleep(5)  # Kirim data setiap 5 detik

# Background task untuk memantau trafik HTTP
def send_traffic_data():
    while True:
        traffic_data = capture_http_traffic("eth0")  # Sesuaikan dengan interface jaringan Anda
        socketio.emit('update_traffic', {'traffic': traffic_data})  # Kirim data trafik ke frontend
        time.sleep(5)

@socketio.on('connect')
def handle_connect():
    emit('update_devices', {'data': 'Sistem Online, Memantau Perangkat dan Trafik'})
    socketio.start_background_task(send_device_data)  # Memulai task untuk perangkat
    socketio.start_background_task(send_traffic_data)  # Memulai task untuk trafik
