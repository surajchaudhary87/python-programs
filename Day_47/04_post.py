from flask import request

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    return jsonify(data), 201