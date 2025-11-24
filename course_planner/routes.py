from flask import render_template
from course_planner import app


@app.route("/")
@app.route("/welcome")
def welcome():
    return render_template("welcome.html", title="Welcome")


@app.route("/about")
def about():
    return render_template("about.html", title="About")


@app.route("/signup")
def signup():
    return render_template("sign_up.html", title="Sign Up")


@app.route("/login")
def login():
    return render_template("login.html", title="Login")

@app.route("/mfa")
def mfa():
    return render_template("mfa.html", title="MFA")


@app.route("/home")
def home():
    return render_template("user_home.html", title="Home")


@app.route("/account")
def account():
    return render_template("user_settings.html", title="Account")


@app.route("/planner")
def planner():
    return render_template("user_planner.html", title="Plan Course")