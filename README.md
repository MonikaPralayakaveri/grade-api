# 🎓 Grade Calculator REST API

A fully functional, production-ready REST API built with Python, Flask, and SQLite. This project provides a complete CRUD (Create, Read, Update, Delete) system to manage student records, automatically calculating their average scores and assigning academic grades based on their marks.

## 🚀 Features

- **Full CRUD Operations:** Manage student records seamlessly.
- **Automated Grading:** Calculates averages and letter grades automatically based on an array of test scores.
- **Robust Validation Pipeline:** Ensures data integrity by catching missing fields, negative ages, and invalid mark formats.
- **Standardized Error Handling:** Returns proper HTTP Status Codes (`201 Created`, `400 Bad Request`, `404 Not Found`, etc.) and structured JSON error messages.
- **Lightweight Database:** Uses SQLite to persistently store data locally without complex setup.

---

## 🛠️ Technology Stack

- **Backend Framework:** Python / Flask
- **Database:** SQLite3
- **Architecture:** RESTful API

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/grade-api.git
   cd grade-api
   ```

2. **Create a Virtual Environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   python app.py
   ```
   *The server will start locally on `http://127.0.0.1:5000/`*

---

## 📡 API Endpoints (The Contract)

### 1. Create a Student (`POST /grade`)
Creates a new student record and calculates their grade.
- **Request Body:**
  ```json
  {
      "name": "Alice Johnson",
      "age": 20,
      "marks": [85, 90, 95]
  }
  ```
- **Success Response:** `201 Created`

### 2. Get All Students (`GET /students`)
Retrieves a list of all students in the database.
- **Success Response:** `200 OK`

### 3. Get a Single Student (`GET /students/<id>`)
Retrieves details for a specific student by their Database ID.
- **Success Response:** `200 OK`
- **Error Response:** `404 Not Found` (If ID does not exist)

### 4. Update a Student (`PUT /students/<id>`)
Fully updates a student's data and recalculates their grade.
- **Request Body:**
  ```json
  {
      "name": "Alice Johnson",
      "age": 21,
      "marks": [100, 100, 100]
  }
  ```
- **Success Response:** `200 OK`
- **Error Response:** `400 Bad Request` (Invalid data) or `404 Not Found`

### 5. Delete a Student (`DELETE /students/<id>`)
Removes a student permanently from the database.
- **Success Response:** `200 OK`
  ```json
  {
      "message": "Student 1 deleted successfully"
  }
  ```