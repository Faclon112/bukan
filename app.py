from flask import Flask, request, jsonify, render_template
from werkzeug.security import generate_password_hash
import requests
import os
from datetime import datetime

app = Flask(__name__)

BOT_TOKEN = "7663129566:AAHerHEiCOYkpGo9ezUIxXHTXA-XsfDJOPw"
CHAT_ID = "-5083553667"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register():

    name = request.form.get("name")
    username = request.form.get("username")
    password = request.form.get("password")
    phone = request.form.get("phone")

    latitude = request.form.get("latitude")
    longitude = request.form.get("longitude")

    photo = request.files.get("photo")

    password_hash = generate_password_hash(
        password,
        method="pbkdf2:sha256"
    )

    # Simpan ke database jika diperlukan
    # password_hash digunakan, bukan password asli

    waktu = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    filename = f"{int(datetime.now().timestamp())}.jpg"
    filepath = os.path.join(UPLOAD_FOLDER, filename)

    if photo:
        photo.save(filepath)

    pesan = f"""
📋 REGISTRASI KARYAWAN

👤 Nama : {name}
🆔 Username : {username}
📱 Nomor HP : {phone}

🕒 Waktu :
{waktu}

📍 Latitude :
{latitude}

📍 Longitude :
{longitude}

🗺 Maps :
https://maps.google.com/?q={latitude},{longitude}
"""

    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        data={
            "chat_id": CHAT_ID,
            "text": pesan
        }
    )

    if photo:
        with open(filepath, "rb") as img:
            requests.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto",
                data={
                    "chat_id": CHAT_ID,
                    "caption": f"Foto registrasi {name}"
                },
                files={
                    "photo": img
                }
            )

    return jsonify({
        "success": True,
        "message": "Registrasi berhasil"
    })

if __name__ == "__main__":
    app.run(debug=True)