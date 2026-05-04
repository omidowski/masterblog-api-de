from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # CORS für alle Routen aktivieren

# Beispiel-Daten
POSTS = [
    {"id": 1, "title": "First post", "content": "This is the first post."},
    {"id": 2, "title": "Second post", "content": "This is the second post."},
]

# ------------------------------
# Schritt 1: "List"-Endpunkt
# ------------------------------
@app.route('/api/posts', methods=['GET'])
def get_posts():
    posts = POSTS.copy()

    sort_field = request.args.get('sort')
    direction = request.args.get('direction', 'asc')

    if sort_field:
        if sort_field not in ['title', 'content']:
            return jsonify({"error": "Ungültiges Sortierfeld"}), 400
        if direction not in ['asc', 'desc']:
            return jsonify({"error": "Ungültige Sortierrichtung"}), 400

        reverse = direction == 'desc'
        posts.sort(key=lambda x: x[sort_field], reverse=reverse)

    return jsonify(posts)

# ------------------------------
# Schritt 2: "Add"-Endpunkt
# ------------------------------
@app.route('/api/posts', methods=['POST'])
def add_post():
    data = request.get_json() or {}

    new_id = max([p['id'] for p in POSTS], default=0) + 1

    new_post = {
        "id": new_id,
        "title": data.get("title", ""),
        "content": data.get("content", "")
    }

    POSTS.append(new_post)
    return jsonify(new_post), 201

# ------------------------------
# Schritt 3: "Delete"-Endpunkt
# ------------------------------
@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    post = next((p for p in POSTS if p['id'] == post_id), None)

    if not post:
        return jsonify({"error": "Beitrag nicht gefunden"}), 404

    POSTS.remove(post)
    return jsonify({"message": "Beitrag gelöscht"}), 200

# ------------------------------
# Schritt 4: "Update"-Endpunkt
# ------------------------------
@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    post = next((p for p in POSTS if p['id'] == post_id), None)

    if not post:
        return jsonify({"error": "Beitrag nicht gefunden"}), 404

    data = request.get_json() or {}

    if "title" in data:
        post["title"] = data["title"]

    if "