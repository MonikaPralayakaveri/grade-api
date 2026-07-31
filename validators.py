def validate_student_data(data):
    
    result = validate_json(data)
    if result:
        return result
    
    result = validate_required_fields(data)
    if result:
        return result
    
    age = data["age"]
    marks = data["marks"]
    
    result = validate_age(age)
    if result:
        return result
    
    result = validate_marks(marks)
    if result:
        return result
    
    return None
    
def validate_json(data):
    if data is None:
        return jsonify({
            "error": "request body must contain JSON"
        }), 400 #Response + Status Code

def validate_required_fields(data):
    if "name" not in data:
        return jsonify({
            "error": "name is requried"
        }), 400 #Response + Status Code
        
    if "age" not in data:
        return jsonify({
            "error": "age is required"
        }), 400 #Response + Status Code
    
    if "marks" not in data:
        return jsonify({
            "error": "marks are required"
        }), 400 #Response + Status Code
        

def validate_age(age):
    if age<0:
        return jsonify({
            "error": "age cannot be negative"
        }), 400 #Response + Status Code

def validate_marks(marks):
    if not isinstance(marks, list):#is it list?
        return jsonify({
            "error": "marks must be a list"
        }), 400
    if not marks:#it it empty?
        return jsonify({
            "error": "marks cannot be empty"
        }), 400
        
    for mark in marks:#loop through every mark
        if mark<0 or mark > 100:
            return jsonify({
                "error": "each mark must be between 0 and 100"
            }), 400

    
        
    
            