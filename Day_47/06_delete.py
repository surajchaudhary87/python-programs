@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    return jsonify({
        "message": "Student deleted",
        "id": student_id
    })