from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/student")
def student():
    data = {
        "id": 1,
        "name": "Suraj",
        "course": "BCA"
    }

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)