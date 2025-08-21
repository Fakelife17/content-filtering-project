from flask import Flask

app = Flask(__name__)

# Menambahkan route sebagai contoh
@app.route('/')
def home():
    return "Hello, World!"
