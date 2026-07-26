# Grade Calculator REST API

A beginner-friendly REST API built using Flask.

The API accepts a student's details, validates the input, calculates the average marks, assigns a grade, and returns the result in JSON format.

---

## Features

- Receive student details through a POST request
- Validate incoming data
- Calculate average marks
- Assign grades (A, B, C, D, F)
- Return JSON responses
- Proper HTTP status codes
- Organized using Routes, Services and Validators

---

## Technologies Used

- Python
- Flask

---

## Project Structure

```
grade-api/
│
├── app.py
├── routes.py
├── services.py
├── validators.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository.

Install dependencies.

```bash
pip install -r requirements.txt
```

Run the application.

```bash
python app.py
```

The server starts on

```
http://127.0.0.1:5000
```

---

## API Endpoint

### POST /grade

Example Request

```json
{
    "name": "Rohan",
    "age": 20,
    "marks": [90, 80, 85]
}
```

Example Response

```json
{
    "name": "Rohan",
    "age": 20,
    "average": 85.0,
    "grade": "B"
}
```

---

## Author

Monika