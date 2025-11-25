from flask import render_template, request, session, url_for, redirect
from course_planner import app
import course_planner.services as services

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


@app.route("/login", methods=["POST", "GET"])
def login():
    render_template("login.html", title="Login")
    username = request.form.get('username')
    password = request.form.get('password')
    log_in = services.login_account(username, password)
    if log_in:
        mfa(username)
    else:
        login()

@app.route("/mfa")
def mfa(username):
    render_template("mfa.html", title="MFA")
    code = services.get_2fa_code(username)
    input_code = request.form["mfa_code"]
    if code == input_code:
        home()
    else:
        mfa(username)

@app.route("/home")
def home():
    return render_template("user_home.html", title="Home")


@app.route("/account")
def account():
    return render_template("user_settings.html", title="Account")


@app.route("/planner")
def planner():
    return render_template("user_planner.html", title="Plan Course")