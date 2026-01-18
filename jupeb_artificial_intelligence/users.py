# users.py
# JUPEB AI Tutor - User management system

# Temporary in-memory database
users = {}

def register(username, password):
    username = username.strip().lower()

    if not username or not password:
        return "Username and password cannot be empty."

    if username in users:
        return "Username already exists."

    users[username] = {
        "password": password,
        "questions_asked": 0,
        "mock_tests": []
    }
    return "Registration successful."

def login(username, password):
    username = username.strip().lower()

    if username in users and users[username]["password"] == password:
        return "Login successful."

    return "Invalid username or password."

def save_progress(username):
    username = username.strip().lower()

    if username in users:
        users[username]["questions_asked"] += 1

def save_mock_test(username, score, total):
    username = username.strip().lower()

    if username in users:
        users[username]["mock_tests"].append({
            "score": score,
            "total": total
        })

def get_user_progress(username):
    username = username.strip().lower()

    if username in users:
        return {
            "questions_asked": users[username]["questions_asked"],
            "mock_tests": users[username]["mock_tests"]
        }

    return None
