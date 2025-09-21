from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow requests from any device

# ✅ Add the home route here
@app.route("/")
def home():
    return "Flask server is running! Use the form to predict marks."

# Your predict route
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    hours = data["hours"]
    attendance = data["attendance"]
    predicted_marks = hours * 5 + attendance * 0.3  # example logic
    return jsonify({"predicted_marks": predicted_marks})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
