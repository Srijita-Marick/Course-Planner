# TODO: This should be turned into routes.py
import os
from flask import Flask, render_template, flash, redirect, request, session
from dotenv import load_dotenv
import services
from extensions import db, migrate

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

from model import Account

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    accounts = Account.query.all()
    return render_template("index_2.html", accounts=accounts)

@app.route("/add", methods=["POST"])
def add():
    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]
    mfa = request.form["mfa"]

    services.create_account(username=username, email=email, password=password, mfa=mfa)
    return redirect("/")

@app.route("/add_course", methods=["POST"])
def add_course():
    section_id = request.form["section_id"]
    msg = services.withdraw_course(10110000, section_id)
    show_courses_enrolled()
    flash(msg)  # success message
    return redirect("/home")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    account = services.login_account(username=username, password=password)
    if account:
        session["username"] = account.username
        show_courses_enrolled()
        flash("Login successful!")  # success message
        return redirect("/home")
    else:
        flash("Invalid username or password")  # error message
        return redirect("/")

@app.route("/home")
def show_courses_enrolled():
    username = session["username"]
    student = services.get_student_by_username(username=username)
    student_id = student.student_id
    if student_id:
        courses = services.create_list_of_enrolled_courses(student_id=10110000)
        history = services.get_courses_taken(student_id=10110000)
        return render_template("index.html", courses=courses, history=history)
    return None

def sign_out():
    session["username"] = None
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)