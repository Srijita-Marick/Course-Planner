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
    return render_template("index.html", accounts=accounts)

@app.route("/add", methods=["POST"])
def add():
    username = request.form["username"]
    email = request.form["email"]
    password = request.form["password"]
    mfa = request.form["mfa"]

    services.create_account(username=username, email=email, password=password, mfa=mfa)
    return redirect("/")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    account = services.login_account(username=username, password=password)
    if account:
        session["username"] = account.username
        flash("Login successful!")  # success message
        return redirect("/")
    else:
        flash("Invalid username or password")  # error message
        return redirect("/")

def sign_out():
    session["username"] = None
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)