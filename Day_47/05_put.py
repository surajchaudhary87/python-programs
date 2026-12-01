@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    return jsonify({
        "message": "Student updated",
        "id": student_id,
        "data": data
    })