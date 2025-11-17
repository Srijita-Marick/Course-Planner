from flask import Flask, render_template, url_for, flash, redirect
from flask_wtf import FlaskForm

from model import db, migrate       #connect to the database and migration setup 

app = Flask(__name__)
 
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:password1234@localhost/coursePlannerDatabase'

db.init_app(app)                #initialize the database with the Flask app
migrate.init_app(app, db)       #initialize migration with the Flask app and database

@app.route("/")
def signup():
    return "Sign Up Page"

if __name__ == "__main__":
    app.run(debug=True)