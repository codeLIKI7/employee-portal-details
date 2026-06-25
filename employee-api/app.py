from flask import Flask, jsonify, request

app = Flask(__name__)

# Simple in-memory user database
users = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
}

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(list(users.values()))

# GET single user
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user:
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

# CREATE new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    new_id = max(users.keys()) + 1 if users else 1
    users[new_id] = {"id": new_id, "name": data['name'], "email": data['email']}
    return jsonify(users[new_id]), 201

# UPDATE user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    data = request.json
    users[user_id].update(data)
    return jsonify(users[user_id])

# DELETE user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    
    deleted = users.pop(user_id)
    return jsonify({"message": "User deleted", "user": deleted})

if __name__ == '__main__':
    app.run(debug=True, port=5000)