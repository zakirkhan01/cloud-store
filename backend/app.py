from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

@app.route("/")
def home():
    return "Cloud Store Backend is running!"

@app.route("/api/products")
def products():
    return jsonify([
        {"name": "Laptop", "price": 50000},
        {"name": "Mobile", "price": 20000},
        {"name": "Keyboard", "price": 2000}
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)