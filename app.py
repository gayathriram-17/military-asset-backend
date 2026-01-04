import os
from flask import Flask, jsonify, request
from flask_cors import CORS
from flask import Flask, jsonify, request

app = Flask(__name__)
CORS(app)


TOKEN = "mysecrettoken123"


def check_token():
    token = request.headers.get("Authorization")
    if token != TOKEN:
        return False
    return True


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"message": "No data received"}), 400

    email = data.get("email")
    password = data.get("password")

    if email == "admin@test.com" and password == "admin123":
        return jsonify({
            "message": "Login successful",
            "token": TOKEN
        })
    else:
        return jsonify({"message": "Invalid credentials"}), 401


@app.route("/dashboard", methods=["GET"])
def dashboard():
    if not check_token():
        return jsonify({"message": "Unauthorized"}), 401

    return jsonify({
        "message": "Welcome Admin, Dashboard access granted"
    })


@app.route("/assets", methods=["GET"])
def assets():
    if not check_token():
        return jsonify({"message": "Unauthorized"}), 401

    return jsonify([
        {"id": 1, "name": "Rifle", "type": "Weapon"},
        {"id": 2, "name": "Tank", "type": "Vehicle"},
        {"id": 3, "name": "Ammunition Box", "type": "Ammunition"}
    ])


@app.route("/users", methods=["GET"])
def users():
    if not check_token():
        return jsonify({"message": "Unauthorized"}), 401

    return jsonify([
        {"id": 1, "name": "Admin", "role": "ADMIN"},
        {"id": 2, "name": "Officer", "role": "OFFICER"}
    ])


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3000))
    app.run(host="0.0.0.0", port=port)