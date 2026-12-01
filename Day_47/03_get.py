@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)