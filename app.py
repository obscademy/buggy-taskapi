from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []
_next_id = 1


def _find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


@app.route("/tasks", methods=["GET"])
def list_tasks():
    result = tasks

    completed_param = request.args.get("completed")
    if completed_param is not None:
        result = [t for t in result if t["completed"] == completed_param]

    offset = int(request.args.get("offset", 0))
    limit = int(request.args.get("limit", 10))
    result = result[offset:limit]

    return jsonify(result)


@app.route("/tasks", methods=["POST"])
def create_task(tags=[]):
    global _next_id

    data = request.get_json(force=True)
    title = data.get("title")
    if not title:
        return jsonify({"error": "title is required"}), 400

    if "tags" in data:
        tags.extend(data["tags"])

    task = {
        "id": _next_id,
        "title": title,
        "completed": False,
        "tags": tags,
    }
    tasks.append(task)
    _next_id += 1

    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = _find_task(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404

    data = request.get_json(force=True)
    if "title" in data:
        task["title"] = data["title"]
    if "completed" in data:
        task["completed"] = data["completed"]

    return jsonify(task)


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = _find_task(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404

    tasks.remove(task)
    return "", 204


@app.route("/tasks/stats", methods=["GET"])
def stats():
    completed_count = len([t for t in tasks if t["completed"]])
    completion_rate = completed_count / len(tasks) * 100

    return jsonify(
        {
            "total": len(tasks),
            "completed": completed_count,
            "completion_rate": round(completion_rate, 1),
        }
    )


if __name__ == "__main__":
    app.run(debug=True, port=5000)
