from flask import Flask, jsonify, request

from database import get_all_symptoms
from recommender import recommend

app = Flask(__name__)


@app.route("/")
def home():
    # The web page lives in backend/static/index.html.
    return app.send_static_file("index.html")


@app.route("/api/hello")
def hello():
    return jsonify({"message": "Hello from Flask", "status": "ok"})


@app.route("/symptoms")
def symptoms_route():
    # The list the web page turns into buttons.
    return jsonify({"ok": True, "symptoms": get_all_symptoms()})


@app.route("/recommend", methods=["POST"])
def recommend_route():
    # Read the patient's answers sent as JSON; None if the body is not JSON.
    data = request.get_json(silent=True)

    # All the checking and thinking happens in recommend().
    reply = recommend(data)

    # 200 means success, 400 means the request itself was wrong.
    status = 200 if reply["ok"] else 400
    return jsonify(reply), status


if __name__ == "__main__":
    app.run(debug=True)
