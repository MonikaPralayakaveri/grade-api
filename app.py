from flask import Flask, request, jsonify
from services import calculate_grade
from validators import validate_student_data
from routes import register_routes

app = Flask(__name__)

register_routes(app)


if __name__ == "__main__":
    app.run(debug=True)
    