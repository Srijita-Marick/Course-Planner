import os
from flask import Flask
from dotenv import load_dotenv
from course_planner.extensions import db, migrate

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

from course_planner.errors.handlers import errors
app.register_blueprint(errors)

from course_planner.main import routes