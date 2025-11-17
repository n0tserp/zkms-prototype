from flask import Flask, request, jsonify
from .verifier import verify_proof
import os

app = Flask(__name__)
COMMIT_DB = "commits.txt"

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    commit = data["commit"]
    proof = data["proof"]

    if verify_proof(commit, proof):
        with open(COMMIT_DB, "a") as f:
            f.write(commit + "\n")
        return jsonify({"status": "accepted", "commit": commit})
    return jsonify({"status": "rejected"}), 400

@app.route("/verify/<commit>", methods=["GET"])
def check(commit):
    if os.path.exists(COMMIT_DB):
        with open(COMMIT_DB) as f:
            if commit in f.read():
                return jsonify({"exists": True})
    return jsonify({"exists": False})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)