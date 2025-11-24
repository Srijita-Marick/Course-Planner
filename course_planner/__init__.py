import os
from flask import Flask
import pymysql
from course_planner.extensions import db, migrate
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "Certainly! Here's a secret key."

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate.init_app(app, db)