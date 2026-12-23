from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "kiran", "branch": "cse"},
    {"id": 2, "name": "ran", "branch": "ece"},
    {"id": 3, "name": "ram", "branch": "it"}
]

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/')
def home():
    return "welcome to student web service"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)







