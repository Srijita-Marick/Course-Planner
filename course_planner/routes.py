from functools import reduce
from math import *

import flask
from flask import render_template, request, session, url_for, redirect, flash
from course_planner import app
import course_planner.services as services


@app.route("/")
@app.route("/welcome")
def welcome():
    if session.get("logged_in_user"):
        return redirect(url_for("home"))

    return render_template("welcome.html", title="Welcome")


@app.route("/about")
def about():
    return render_template("about.html", title="About")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if session.get("logged_in_user"):
        return redirect(url_for("home"))

    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        sign_up = services.create_account(username, email, password)
        if not sign_up:
            flash.message = "Sign Up Unsuccessful"
            return redirect(url_for("signup"))
        session["temp_user"] = username
        return redirect(url_for("mfa"))
    return render_template("sign_up.html", title="Sign Up")


@app.route("/login", methods=["POST", "GET"])
def login():
    if session.get("logged_in_user"):
        return redirect(url_for("home"))

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        log_in = services.login_account(username, password)
        if not log_in or log_in.password != password:
            flash.message = "Incorrect username or password"
            return redirect(url_for("login"))
        session["temp_user"] = username
        return redirect(url_for("mfa"))
    return render_template("login.html", title="Login")


@app.route("/mfa", methods=["POST", "GET"])
def mfa():
    if not session.get("temp_user"):
        return redirect(url_for("login"))

    if session.get("logged_in_user"):
        return redirect(url_for("home"))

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
            session["password"] = services.get_account_by_username(username).password
            session["name"] = services.get_student_by_username(username).name
            session["email"] = services.get_account_by_username(username).email
            session["student_id"] = services.get_student_by_username(username).student_id
            session["degree"] = services.get_student_by_username(username).degree
            session["year"] = services.get_student_by_username(username).year_of_study
            session.pop("temp_user", None)
            session.pop("code", None)
            return redirect(url_for('home'))
        return render_template("mfa.html", title="Authenticate")


def time_to_index(time):
    hour, minute = time.split(":")
    hour = int(hour)
    minute = int(minute)
    index = (hour - 8) * 2 + ceil(minute / 30)
    return index


def schedule_from_courses(courses):
    times = ["08:00", "08:30", "09:00", "09:30", "10:00", "10:30", "11:00", "11:30",
             "12:00", "12:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30",
             "16:00", "16:30", "17:00", "17:30", "18:00", "18:30", "19:00", "19:30", "20:00",]
    days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
    colours = ["#00F18C", "#00d993", "#00c098", "#00a69a", "#008d99",
               "#007494", "#3175a5", "#5c73af", "#856eae", "#a968a4", "#c56390"]

    schedule = [[['', '', '', '', ''] for _ in range(len(days))] for _ in range(len(times))]
    #          days             times
    # print(len(schedule[0]), len(schedule))
    schedule_cells = [["empty" for _ in range(len(days))] for _ in range(len(times))]
    cell_colour = [["" for _ in range(len(days))] for _ in range(len(times))]

    course_num = 0
    for course in courses:
        course_day_str = course[4]
        if course_day_str == "MWF":
            course_days = [0, 2, 4]
        else:
            course_days = [1, 3]
        startTime = course[5]
        endTime = course[6]

        startIndex = time_to_index(startTime)
        endIndex = time_to_index(endTime)
        duration = endIndex - startIndex

        for day in course_days:
            for d in range(startIndex, endIndex):
                # print(day, d)
                schedule[d][day] = course
                cell_colour[d][day] = colours[course_num]
                if d == startIndex:
                    schedule_cells[d][day] = "start " + str(duration)
                elif d == endIndex - 1:
                    schedule_cells[d][day] = "end"
                else:
                    schedule_cells[d][day] = "continue"
        course_num += 1

    return schedule, schedule_cells, times, days, cell_colour


@app.route("/home")
def home():
    # Get the logged-in user from session
    username = session.get("logged_in_user")
    if not username:
        return redirect(url_for("login"))

    enrolled_courses = services.create_list_of_enrolled_courses(session["student_id"])
    waitlisted_courses = services.create_list_of_waitlisted_courses(session["student_id"])
    courseList = []
    for course in enrolled_courses:
        #                         0                     1                  2                  3               4            5             6
        courseList.append([course.course_name, course.course_code, course.instructor, course.room_number, course.day, course.start, course.end])
    for course in waitlisted_courses:
        courseList.append([course.course_name, course.course_code, course.instructor, course.room_number, course.day, course.start, course.end])
    schedule, schedule_cells, times, days, cell_colour = schedule_from_courses(courseList)
    return render_template("user_home.html", username=session["logged_in_user"], name=session["name"],
                           email=session["email"], student_id=session["student_id"], degree=session["degree"],
                           year=session["year"],
                           title="Home", schedule=schedule, schedule_cells=schedule_cells, times=times, days=days, cell_colour=cell_colour)


@app.route("/logout")
def logout():
    session.pop("logged_in_user", None)
    return redirect(url_for("welcome"))


@app.route("/account", methods=["GET", "POST"])
def account():
    username = session.get("logged_in_user")
    if not username:
        return redirect(url_for("login"))

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]
        name = request.form["name"]
        degree = request.form["degree"]
        year = request.form["year"]

        if password != confirm_password:
            flash("Passwords don't match")
            return redirect(url_for("account"))
        else:
            services.reset_account_password_by_username(username, password)
            services.change_student_name_by_username(username, name)
            services.change_student_degree_by_username(username, degree)
            services.change_student_year_by_username(username, year)
            session["password"] = password
            session["name"] = name
            session["degree"] = degree
            session["year"] = year
            change_email = services.change_account_email_by_username(username, email)
            if not change_email:
                flash("Error: Could not change email, email might be taken already")
            else:
                session["email"] = email
                # flash.message = "Successfully changed email"
            flash("Successfully changed account details")
            return redirect(url_for("account"))

    return render_template("user_settings.html", title="Account", username=session["logged_in_user"], name=session["name"],
                           email=session["email"], student_id=session["student_id"], degree=session["degree"], year=session["year"])


@app.route("/planner")
def planner():
    # Get the logged-in user from session
    username = session.get("logged_in_user")
    if not username:
        return redirect(url_for("login"))

    # Get student ID from username
    student = services.get_student_by_username(username)
    if not student:
        return redirect(url_for("home"))

    return render_template("user_planner.html", title="Plan Course", student_id=student.student_id)

#    return render_template("user_planner.html", title="Plan Course")
