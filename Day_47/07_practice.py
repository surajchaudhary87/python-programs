
from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary student storage
students = {
    1: {
        "id": 1,
        "name": "Suraj",
        "course": "BCA"
    },
    2: {
        "id": 2,
        "name": "Rahul",
        "course": "BBA"
    }
}

# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Student REST API",
        "available_routes": [
            "GET /students",
            "GET /students/<id>",
            "POST /students",
            "PUT /students/<id>",
            "DELETE /students/<id>"
        ]
    })


# GET: View all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(list(students.values()))


# GET: View one student
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    student = students.get(student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student)


# POST: Add a student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Send valid JSON data"}), 400

    name = data.get("name")
    course = data.get("course")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400

    if not isinstance(course, str) or not course.strip():
        return jsonify({"error": "Valid course is required"}), 400

    new_id = max(students.keys(), default=0) + 1

    new_student = {
        "id": new_id,
        "name": name.strip(),
        "course": course.strip()
    }

    students[new_id] = new_student

    return jsonify(new_student), 201


# PUT: Update a student
@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Send valid JSON data"}), 400

    name = data.get("name")
    course = data.get("course")

    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400

    if not isinstance(course, str) or not course.strip():
        return jsonify({"error": "Valid course is required"}), 400

    students[student_id] = {
        "id": student_id,
        "name": name.strip(),
        "course": course.strip()
    }

    return jsonify({
        "message": "Student updated successfully",
        "student": students[student_id]
    })


# DELETE: Delete a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    if student_id not in students:
        return jsonify({"error": "Student not found"}), 404

    deleted_student = students.pop(student_id)

    return jsonify({
        "message": "Student deleted successfully",
        "student": deleted_student
    })


if __name__ == "__main__":
    app.run(debug=True)
