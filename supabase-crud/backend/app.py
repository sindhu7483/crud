from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="../frontend", template_folder="../frontend")

items = [
    {"id": 1, "name": "Sample item"}
]
next_id = 2

@app.route("/")
def index():
    return app.send_static_file("index.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(app.static_folder, path)

@app.route("/api/items", methods=["GET", "POST"])
def item_list():
    global next_id
    if request.method == "GET":
        return jsonify(items)

    payload = request.get_json() or {}
    name = payload.get("name", "").strip()
    if not name:
        return jsonify({"error": "Name is required."}), 400

    item = {"id": next_id, "name": name}
    next_id += 1
    items.append(item)
    return jsonify(item), 201

@app.route("/api/items/<int:item_id>", methods=["PUT", "DELETE"])
def item_detail(item_id):
    for item in items:
        if item["id"] == item_id:
            if request.method == "DELETE":
                items.remove(item)
                return jsonify({"message": "Item deleted."})

            payload = request.get_json() or {}
            name = payload.get("name", "").strip()
            if not name:
                return jsonify({"error": "Name is required."}), 400

            item["name"] = name
            return jsonify(item)

    return jsonify({"error": "Item not found."}), 404

@app.route("/api/ai", methods=["POST"])
def ai_chat():
    payload = request.get_json() or {}
    message = payload.get("message", "").strip()
    if not message:
        return jsonify({"answer": "Please write a question about the items database."}), 400

    prompt = message.lower()
    count = len(items)
    item_names = ", ".join(item["name"] for item in items) if items else "no items"

    if "how many" in prompt or "count" in prompt or "number" in prompt:
        answer = f"There are {count} item(s) in the database."
    elif "list" in prompt or "what items" in prompt or "items" in prompt:
        answer = f"Current items: {item_names}."
    elif "name" in prompt and ("item" in prompt or "items" in prompt):
        answer = f"The item names are: {item_names}."
    elif "first" in prompt and "item" in prompt:
        answer = f"The first item is: {items[0]['name']}" if items else "There are no items in the database."
    elif "last" in prompt and "item" in prompt:
        answer = f"The last item is: {items[-1]['name']}" if items else "There are no items in the database."
    elif "database" in prompt or "app" in prompt:
        answer = "I only answer questions about the current local item database in this app."
    else:
        answer = "I can only answer questions about the current item database. Please ask about item names, counts, or list content."

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
