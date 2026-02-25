from flask import Flask, request, jsonify

app = Flask(__name__)


USER_DB = {"user": "pass"}
VALID_TOKEN = "abc123token"

ORDERS = [
    {"id": 1, "item": "Laptop"},
    {"id": 2, "item": "Phone"}
]

USERS = {}
user_counter = 1



@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()


    if not data:
        return jsonify({"error": "Request body missing"}), 400

    username = data.get("username")
    password = data.get("password")

    if username == "" or password == "":
        return jsonify({"error": "Missing username or password"}), 400


    if username == "crash":
        raise Exception("Simulated server failure")


    if USER_DB.get(username) == password:
        return jsonify({
            "token": VALID_TOKEN,
            "message": "Login successful"
        }), 200


    return jsonify({"error": "Invalid credentials"}), 401



@app.route("/profile", methods=["GET"])
def profile():
    auth = request.headers.get("Authorization")

    if auth != f"Bearer {VALID_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({
        "name": "Deepak",
        "role": "QA Engineer"
    }), 200



@app.route("/orders", methods=["GET", "POST"])
def orders():
    auth = request.headers.get("Authorization")

    if auth != f"Bearer {VALID_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    if request.method == "GET":
        return jsonify({"orders": ORDERS}), 200

    if request.method == "POST":
        data = request.get_json()

        new_order = {
            "id": len(ORDERS) + 1,
            "item": data.get("item"),
            "quantity": data.get("quantity")
        }

        ORDERS.append(new_order)
        return jsonify(new_order), 201



@app.route("/users", methods=["POST"])
def create_user():
    global user_counter

    auth = request.headers.get("Authorization")
    if auth != f"Bearer {VALID_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()

    user = {
        "id": user_counter,
        "username": data.get("username"),
        "password": data.get("password")
    }

    USERS[user_counter] = user
    user_counter += 1

    return jsonify(user), 201


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    auth = request.headers.get("Authorization")
    if auth != f"Bearer {VALID_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    user = USERS.get(user_id)
    if user:
        return jsonify(user), 200

    return jsonify({"error": "User not found"}), 404


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    auth = request.headers.get("Authorization")
    if auth != f"Bearer {VALID_TOKEN}":
        return jsonify({"error": "Unauthorized"}), 401

    if USERS.pop(user_id, None):
        return jsonify({"message": "User deleted"}), 200

    return jsonify({"error": "User not found"}), 404



if __name__ == "__main__":
    app.run(debug=True)
