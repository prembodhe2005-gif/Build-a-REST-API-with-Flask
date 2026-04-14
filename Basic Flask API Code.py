from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample data
students = [
    {"id": 1, "name": "Raj"},
    {"id": 2, "name": "Amit"}
]

# Home
@app.route('/')
def home():
    return "API is running"

# GET all
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

# POST
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    new_student = {
        "id": len(students) + 1,
        "name": data["name"]
    }
    students.append(new_student)
    return jsonify(new_student)

# Run server
if __name__ == '__main__':
    app.run(debug=True)