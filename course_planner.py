import os
from flask import Flask, render_template, url_for, flash, redirect
from flask_wtf import FlaskForm
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

from model import db, migrate       #connect to the database and migration setup

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

db.init_app(app)                #initialize the database with the Flask app
migrate.init_app(app, db)       #initialize migration with the Flask app and database

@app.route("/")
def signup():
    return "Sign Up Page"

if __name__ == "__main__":
    app.run(debug=True)