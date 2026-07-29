from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "status": "success",
        "message": "Hello! Python API is running on Vercel."
    })

@app.route("/hello")
def hello():
    name = request.args.get("name", "Guest")
    return jsonify({
        "message": f"Hello, {name}!"
    })

# Required for Vercel
app = app