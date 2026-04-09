from flask import Flask, jsonify

app = Flask(__name__)

timetable = {
    "Monday": ["Math", "English", "Physics"],
    "Tuesday": ["Chemistry", "Biology", "History"],
    "Wednesday": ["Math", "Computer", "English"],
    "Thursday": ["Physics", "Chemistry", "PT"],
    "Friday": ["Biology", "Math", "Computer"]
}

@app.route('/')
def home():
    return "Student Timetable API Running"

@app.route('/timetable')
def get_timetable():
    return jsonify(timetable)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)