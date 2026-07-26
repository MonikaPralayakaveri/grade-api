from flask import request, jsonify
from services import calculate_grade
from validators import validate_student_data

def register_routes(app):
    @app.route("/")
    def home():
        return "Welcome to Grade Calculator API"

    @app.route("/grade", methods=["POST"])
    def grade():
        
        data = request.get_json()
        
        result = validate_student_data(data)
        
        if result:
            return result
        
        name = data["name"]
        age = data["age"]
        marks = data["marks"]
        
        average, grade = calculate_grade(marks)
            
        return jsonify({
            "name" :name,
            "age": age,
            "average": average,
            "grade": grade
        })