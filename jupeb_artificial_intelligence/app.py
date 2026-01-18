from flask import Flask, request, jsonify, render_template
from jupeb_ai import generate_answer
from users import register, login, save_progress, save_mock_test, users
import random

app = Flask(__name__)
current_user = {"username": None}

@app.route("/")
def home(): 
    return render_template("index.html")

@app.route("/register", methods=["POST"])
def register_user():
    data = request.get_json()
    return jsonify({"message": register(data["username"], data["password"])})

@app.route("/login", methods=["POST"])
def login_user():
    data = request.get_json()
    message = login(data["username"], data["password"])
    if message == "Login successful.":
        current_user["username"] = data["username"]
    return jsonify({"message": message})

@app.route("/ask", methods=["POST"])
def ask():
    if not current_user["username"]:
        return jsonify({"answer": "Please login first."})
    question = request.get_json()["question"]
    save_progress(current_user["username"])
    answer = generate_answer(question)
    return jsonify({"answer": answer})

@app.route("/mock_test", methods=["POST"])
def mock_test():
    if not current_user["username"]:
        return jsonify({"message": "Please login first."})
    data = request.get_json()
    subject = data.get("subject")
    num_questions = data.get("num_questions", 5)
    # Generate random questions (example)
    questions = [f"Question {i+1} for {subject}" for i in range(num_questions)]
    return jsonify({"questions": questions})

if __name__ == "__main__":
    app.run(debug=True)