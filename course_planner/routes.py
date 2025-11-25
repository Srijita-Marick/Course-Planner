from flask import render_template, request, session, url_for, redirect, flash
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
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        log_in = services.login_account(username, password)
        if not log_in or log_in.password != password:
            flash.message = "Incorrect username or password"
            redirect(url_for("login"))
            return redirect(url_for("login"))
        session["temp_user"] = username
        return redirect(url_for("mfa"))
    return render_template("login.html", title="Login")

@app.route("/mfa", methods=["POST", "GET"])
def mfa():
    if not session.get("temp_user"):
        return redirect(url_for("login"))

    username = session["temp_user"]

    if request.method == "GET":
        email = services.get_account_by_username(username).email
        session["code"] = services.get_2fa_code(email)
        return render_template("mfa.html", title="Authenticate")

    if request.method == "POST":
        if not session.get("code"):
            return redirect(url_for("mfa"))

        code = session["code"]
        input_code = request.form["mfa"]
        if int(code) == int(input_code):
            session["logged_in_user"] = username
            session.pop("temp_user", None)
            session.pop("code", None)
            return redirect(url_for('home'))
        return render_template("mfa.html", title="Authenticate")

@app.route("/home")
def home():
    return render_template("user_home.html", title="Home")

@app.route("/account")
def account():
    return render_template("user_settings.html", title="Account")

@app.route("/planner")
def planner():
    return render_template("user_planner.html", title="Plan Course")