from flask import Flask, render_template, url_for, flash, redirect
from flask_wtf import FlaskForm
from forms import RegistrationForm, LoginForm

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:password123@localhost/'

@app.route("/")
def signup():
    return "Sign Up Page"

if __name__ == "__main__":
    app.run(debug=True)