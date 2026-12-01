from flask import Flask, request, jsonify, send_from_directory
import joblib

app = Flask(__name__)

model = joblib.load("password_strength_model.pkl")

@app.route("/")
def home():
    return send_from_directory("static", "index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    password = data.get("password", "")

    if not isinstance(password, str) or not password:
        return jsonify({"error": "Please enter an example password"}), 400

    features = [[
        len(password),
        sum(c.isupper() for c in password),
        sum(c.islower() for c in password),
        sum(c.isdigit() for c in password),
        sum(not c.isalnum() for c in password)
    ]]

    prediction = int(model.predict(features)[0])

    labels = {0: "Weak", 1: "Medium", 2: "Strong"}

    return jsonify({"prediction": labels[prediction]})

if __name__ == "__main__":
    app.run(debug=False)