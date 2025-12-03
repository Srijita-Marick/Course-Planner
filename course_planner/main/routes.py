from math import *
from flask import render_template, request, session, url_for, redirect, flash
from course_planner import app
import course_planner.services as services
import course_planner.admin_services as admin_services
from flask import jsonify

@app.route("/")
@app.route("/welcome")
def welcome():
    return render_template("welcome.html", title="Welcome")

@app.route("/about")
def about():
    return render_template("about.html", title="About")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        name = request.form["name"]
        year = request.form["year_of_study"]
        email = request.form["email"]
        password = request.form["password"]
        sign_up = services.create_account(username, email, password)
        if not sign_up:
            flash("Sign up unsuccessful, username or email might be taken already", "danger")
            return redirect(url_for("signup"))
        else:
            services.create_student(username=username, name=name, email=email, degree="Computer Science", year_of_study=year)
        flash("Sign up successful", "success")
        session["temp_user"] = username
        return redirect(url_for("mfa"))
    return render_template("sign_up.html", title="Sign Up")

@app.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        log_in = services.login_account(username, password)
        if not log_in:
            flash("Incorrect username or password", "danger")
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
        account = services.get_account_by_username(username)
        if not account:
            flash("Invalid account", "danger")
            return redirect(url_for("login"))
        email = account.email
        session["code"] = services.get_2fa_code(email)
        return render_template("mfa.html", title="Authenticate")

    if request.method == "POST":
        if not session.get("code"):
            return redirect(url_for("mfa"))

        code = session["code"]
        input_code = request.form["mfa"]
        if int(code) == int(input_code):
            session["logged_in_user"] = username
            account = services.get_account_by_username(username)
            session["password"] = account.password if account else None
            student = services.get_student_by_username(username)
            admin = services.get_system_admin_by_username(username)
            if student:
                session["name"] = student.name
                session["email"] = account.email if account else None
                session["student_id"] = student.student_id
                session["degree"] = student.degree
                session["year_of_study"] = student.year_of_study
            elif admin:
                session["admin_username"] = username
                session["admin_name"] = admin.admin_name
                session["admin_email"] = admin.email
                session.pop("student_id", None)
            else:
                # no student record exists; create a minimal student profile automatically
                new_id = services.get_next_student_id()
                new_student = services.create_student(username=username, student_id=new_id, name=account.username if account else username,
                                                        email=account.email if account else '', degree='Computer Science', year_of_study=1)
                session["name"] = new_student.name
                session["email"] = new_student.email
                session["student_id"] = new_student.student_id
                session["degree"] = new_student.degree
                session["year_of_study"] = new_student.year_of_study
            session.pop("temp_user", None)
            session.pop("code", None)
            # If the user has no student profile, redirect to account settings, otherwise home
            if session.get("student_id"):
                return redirect(url_for('home'))
            elif session.get("admin_username"):
                return redirect(url_for('admin_home'))
            else:
                return redirect(url_for('account'))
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

    # If student profile missing, redirect to account page to set up profile
    if not session.get("student_id"):
        return redirect(url_for("account"))

    enrolled_courses = services.create_list_of_enrolled_courses(session["student_id"])
    waitlisted_courses = services.create_list_of_waitlisted_courses(session["student_id"])
    courseList = []
    for course in enrolled_courses:
        #                         0                     1                  2                  3               4            5             6
        courseList.append([course.course_name, course.course_code, course.instructor, course.room_number, course.day, course.start, course.end])
    for course in waitlisted_courses:
        courseList.append([course.course_name, course.course_code, course.instructor, course.room_number, course.day, course.start, course.end])
    schedule, schedule_cells, times, days, cell_colour = schedule_from_courses(courseList)

    course_history = services.get_courses_taken(session["student_id"])
    course_history_list = []
    for course in course_history:
        course_history_list.append([course.course_code, course.grade])

    return render_template("user_home.html", username=session["logged_in_user"], title="Home", schedule=schedule,
                           schedule_cells=schedule_cells, times=times, days=days, cell_colour=cell_colour,
                           course_history_list=course_history_list)

# To be updated
@app.route("/roadmap", methods=["POST", "GET"])
def roadmap():
    if not session.get("student_id"):
        return redirect(url_for("account"))
    student_id = session["student_id"]
    msg = services.get_roadmap(student_id=student_id,concentration='Cloud Computing')
    flash(msg)
    return render_template("index_2.html", msg=msg)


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
        name = request.form["name"]
        degree = request.form["degree"]
        year = request.form["year_of_study"]

        # If there's no student profile, create one
        student = services.get_student_by_username(username)
        if not student:
            # create a new unique student_id
            new_id = services.get_next_student_id()
            services.create_student(username, new_id, name, request.form["email"], degree, int(year))
            session["student_id"] = new_id
        else:
            error = False
            changed = False
            if email != session["email"]:
                change_email = services.change_account_email_by_username(username, email)
                if not change_email:
                    flash("Error: Could not change email, email might be taken already", "danger")
                    error = True
                else:
                    session["email"] = email
                    changed = True

            if not error:
                if name != session["name"]:
                    services.change_student_name_by_username(username, name)
                    session["name"] = name
                    changed = True

                if degree != session["degree"]:
                    services.change_student_degree_by_username(username, degree)
                    session["degree"] = degree
                    changed = True

                if year != session["year_of_study"]:
                    services.change_student_year_by_username(username, int(year))
                    session["year_of_study"] = year
                    changed = True

                if changed:
                    flash("Successfully changed account details", "success")

            return redirect(url_for("account"))

    student = services.get_student_by_username(username)
    if student:
        session.setdefault("name", student.name if hasattr(student, 'name') else "")
        session.setdefault("email", student.email if hasattr(student, 'email') else "")
        session.setdefault("student_id", student.student_id if hasattr(student, 'student_id') else "")
        session.setdefault("degree", student.degree if hasattr(student, 'degree') else "")
        session.setdefault("year_of_study", student.year_of_study if hasattr(student, 'year_of_study') else 1)
    else:
        session.setdefault("name", "")
        session.setdefault("email", "")
        session.setdefault("student_id", "")
        session.setdefault("degree", "")
        session.setdefault("year_of_study", 1)
    return render_template("user_settings.html", title="Account")

@app.route("/password", methods=["POST", "GET"])
def password():
    username = session.get("logged_in_user")
    if not username:
        return redirect(url_for("login"))

    if request.method == "POST":
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            flash("Passwords don't match", "danger")
        else:
            services.reset_account_password_by_username(username, password)
            flash("Successfully changed password", "success")
            return redirect(url_for("password"))

    return render_template("user_password.html", title="Password")

@app.route("/planner")
def planner():
    '''# Get the logged-in user from session
    username = session.get("logged_in_user")
    if not username:
        return redirect(url_for("login"))

    # Get student ID from username
    student = services.get_student_by_username(username)
    if not student:
        return redirect(url_for("home"))'''
    if "logged_in_user" not in session:
        return redirect(url_for("login"))

    return render_template("user_planner.html", title="Course Planner")

@app.route('/api/courses', methods=['GET'])
def api_courses():
    q = request.args.get('q')
    sections = services.get_all_course_sections(q)
    return jsonify(sections)

@app.route('/api/enrolled', methods=['GET'])
def api_enrolled():
    if not session.get('student_id'):
        return jsonify({'error': 'Unauthorized'}), 401
    sid = session['student_id']
    enrolled = services.create_list_of_enrolled_courses(sid)
    waitlisted = services.create_list_of_waitlisted_courses(sid)
    # convert objects to dictionaries for JSON
    def serialize_row(row):
        return {
            'course_name': row.course_name,
            'course_description': row.course_description,
            'prerequisite': row.prerequisite,
            'antirequisite': row.antirequisite,
            'course_code': row.course_code,
            'instructor': row.instructor,
            'room_number': row.room_number,
            'section_id': row.section_id,
            'day': row.day,
            'start': row.start,
            'end': row.end,
            'capacity': getattr(row, 'capacity', None),
            'current_student_number': getattr(row, 'current_student_number', None),
            'waitlist_count': services.get_waitlist_count_for_section(row.section_id) if row and getattr(row, 'section_id', None) else 0,
        }
    return jsonify({
        'enrolled': [serialize_row(r) for r in enrolled],
        'waitlisted': [serialize_row(r) for r in waitlisted]
    })

@app.route('/api/enroll', methods=['POST'])
def api_enroll():
    if not session.get('student_id'):
        return jsonify({'error': 'Unauthorized'}), 401
    sid = session['student_id']
    data = request.get_json() or {}
    section_id = data.get('section_id')
    try:
        section_id = int(section_id)
    except Exception:
        return jsonify({'error': 'Invalid section_id'}), 400
    if not section_id:
        return jsonify({'error': 'Missing section_id'}), 400
    app.logger.info(f"Enroll request student={sid} section={section_id}")
    msg = services.add_course(sid, section_id)
    app.logger.info(f"Enroll result: {msg}")
    # return the current section state, waitlist and remaining seats
    section = services.get_section_by_id(section_id)
    waitlist_count = services.get_waitlist_count_for_section(section_id)
    remaining = None
    if section:
        remaining = section.capacity - section.current_student_number
    return jsonify({'message': msg, 'section': {'section_id': section_id, 'remaining': remaining, 'waitlist_count': waitlist_count}})

@app.route('/api/drop', methods=['POST'])
def api_drop():
    if not session.get('student_id'):
        return jsonify({'error': 'Unauthorized'}), 401
    sid = session['student_id']
    data = request.get_json() or {}
    section_id = data.get('section_id')
    try:
        section_id = int(section_id)
    except Exception:
        return jsonify({'error': 'Invalid section_id'}), 400
    if not section_id:
        return jsonify({'error': 'Missing section_id'}), 400
    app.logger.info(f"Drop request student={sid} section={section_id}")
    msg = services.drop_course(sid, section_id)
    app.logger.info(f"Drop result: {msg}")
    section = services.get_section_by_id(section_id)
    waitlist_count = services.get_waitlist_count_for_section(section_id)
    remaining = None
    if section:
        remaining = section.capacity - section.current_student_number
    return jsonify({'message': msg, 'section': {'section_id': section_id, 'remaining': remaining, 'waitlist_count': waitlist_count}})

@app.route("/adminhome")
def admin_home():
    if not session.get('admin_username'):
        flash('Access denied. Admin privileges required.', 'danger')
        return redirect(url_for('home'))
    return render_template("admin_home.html", title="Admin Dashboard")

@app.route("/admin/remove_student", methods=["POST"])
def admin_remove_student():
    student_id = request.form.get('student_id')
    section_id = request.form.get('section_id')
    result = admin_services.remove_student_from_course(student_id, section_id)
    if result == "Course successfully dropped.":
        flash(f'Student {student_id} removed from section {section_id}', 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/add_student", methods=["POST"])
def admin_add_student():
    student_id = request.form.get('student_id')
    section_id = request.form.get('section_id')
    result = admin_services.add_student_to_course(student_id, section_id)
    if result == "Student successfully enrolled in the course." or result == "Student has been waitlisted.":
        flash(f'Student {student_id} added to section {section_id}', 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/swap_students", methods=["POST"])
def admin_swap_students():
    s1 = request.form.get('student1_id')
    s2 = request.form.get('student2_id')
    s1_section = request.form.get('student1_section_id')
    s2_section = request.form.get('student2_section_id')
    result = admin_services.swap_two_students(s1, s2, s1_section, s2_section)
    if result.startswith("Swap successful:"):
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/update_capacity", methods=["POST"])
def admin_update_capacity():
    section_id = request.form.get('section_id')
    new_capacity = request.form.get('new_capacity')
    result = admin_services.update_class_capacity(section_id, int(new_capacity))
    if result.startswith("Class capacity of"):
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/update_prerequisites", methods=["POST"])
def admin_update_prerequisites():
    section_id = request.form.get('section_id')
    prerequisites = request.form.get('prerequisites')
    result = admin_services.update_course_prerequisites(section_id, prerequisites)
    if result == "Course prerequisites updated successfully":
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/update_antirequisites", methods=["POST"])
def admin_update_antirequisites():
    section_id = request.form.get('section_id')
    antirequisites = request.form.get('antirequisites')
    result = admin_services.update_course_antirequisites(section_id, antirequisites)
    if result == "Course antirequisites updated successfully":
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/update_time", methods=["POST"])
def admin_update_time():
    section_id = request.form.get('section_id')
    start = request.form.get('start_time')
    end = request.form.get('end_time')
    day = request.form.get('day')
    result = admin_services.update_time_of_section(section_id, start, end, day)
    if result == "Time slot updated successfully":
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/update_room", methods=["POST"])
def admin_update_room():
    section_id = request.form.get('section_id')
    new_room = request.form.get('new_room')
    result = admin_services.update_room(section_id, new_room)
    if result == "Room updated successfully":
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

@app.route("/admin/remove_course_history", methods=["POST"])
def admin_remove_course_history():
    student_id = int(request.form.get('student_id'))
    course_code = request.form.get('course_code')
    result = admin_services.remove_course_from_course_history(student_id, course_code)
    if result and "Invalid" in result or "not in" in result:
        flash(result, 'danger')
    else:
        flash(result, 'success')
    return redirect(url_for('admin_home'))

@app.route("/admin/update_grade", methods=["POST"])
def admin_update_grade():
    student_id = request.form.get('student_id')
    course_code = request.form.get('course_code')
    grade = request.form.get('grade')
    result = admin_services.update_grade_in_course_history(student_id, course_code, grade)
    if result == "Grade updated successfully":
        flash(result, 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('admin_home'))

# The following are simply to test if the error pages are working
# NOTE: These pages are for testing purposes only
@app.route("/test-400")
def test_400():
    from flask import abort
    abort(400)

@app.route("/test-401")
def test_401():
    from flask import abort
    abort(401)

@app.route("/test-404")
def test_404():
    from flask import abort
    abort(404)

@app.route("/test-500")
def test_500():
    x = 1 / 0
