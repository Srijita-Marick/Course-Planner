import os
from flask import Flask, render_template, url_for, flash, redirect
from flask_wtf import FlaskForm
from model import db
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate # connect to the database and migration setup

load_dotenv()
db = SQLAlchemy()
migrate = Migrate()

app = Flask(__name__)
app.secret_key = "Certainly! Here's a secret key."

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate.init_app(app, db)      #initialize migration with the Flask app and database

with app.app_context():
    db.create_all()

@app.route("/")
def signup():
    return "Sign Up Page"

if __name__ == "__main__":
    app.run(debug=True)