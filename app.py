from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = os.getenv("SECRET_KEY", "supersecret")

db = SQLAlchemy(app)

# Import routes
from auth import auth_routes
from chatbot import chatbot_routes
from analytics import analytics_routes

app.register_blueprint(auth_routes)
app.register_blueprint(chatbot_routes)
app.register_blueprint(analytics_routes)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
