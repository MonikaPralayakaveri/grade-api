from flask import request, jsonify, json
from services import calculate_grade
from validators import validate_student_data
from database import save_student
from database import get_all_students
from database import student_by_id
from database import update_student
from database import delete_student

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
        save_student(name, age, marks, average, grade)
        
        return jsonify({
            "name" :name,
            "age": age,
            "average": average,
            "grade": grade
        }), 201
    
    @app.route("/students", methods = ['GET'])
    def get_students():
        
        students = get_all_students()
        
        student_list = []
        
        for student in students:
            student_dict = {
                "id": student[0],
                "name":student[1],
                "age":student[2],
                "marks":json.loads(student[3]),
                "average":student[4],
                "grade":student[5]               
            }
            student_list.append(student_dict)
        
        return jsonify(student_list),200
    
    @app.route("/students/<int:id>", methods = ['GET'])
    def get_student(id):
        student = student_by_id(id)
        if student is None:
            return jsonify({
                "error": "Student not found"
            }), 404 #Response + Status Code
        
        student_dict = {
            "id": student[0],
            "name":student[1],
            "age":student[2],
            "marks":json.loads(student[3]),
            "average":student[4],
            "grade":student[5]               
        }
        
        return jsonify(student_dict), 200

    @app.route("/students/<int:id>", methods=['PUT'])
    def put_students(id):

        student = student_by_id(id)

        if student is None:
            return jsonify({
                "error": "Student not found"
            }), 404 

        data = request.get_json()

        result = validate_student_data(data)
        if result:
            return result

        name = data["name"]
        age = data["age"]
        marks = data["marks"]

        average, grade = calculate_grade(marks)
        update_student(name, age, marks, average, grade,id)
        
        return jsonify({
            "name" :name,
            "age": age,
            "average": average,
            "grade": grade
        }), 200 
    
    @app.route("/students/<int:id>", methods=["DELETE"])
    def remove_student(id):
        student = student_by_id(id)

        rows_deleted = delete_student(id)
        
        if rows_deleted == 0:
            return jsonify({
                "error": "Student not found"
            }), 404 
        
        return jsonify({
            "message": f"Student {id} deleted successfully"
            }), 200

        


        