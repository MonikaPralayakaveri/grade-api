from flask import Flask
from routes import register_routes
from database import initialize_database


app = Flask(__name__)

initialize_database()

register_routes(app)


if __name__ == "__main__":
    app.run(debug=True)
    