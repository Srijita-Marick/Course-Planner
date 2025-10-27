import mysql.connector
from flask import Flask, render_template

# app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="password1234",
    database="coursePlannerDatabase"
)


# @app.route("/")
# def index():
#     c = db.cursor()
#     c.execute("SELECT * FROM INSTRUCTOR")
#     r = c.fetchall()
#     return r
#
#
# if __name__ == "__main__":
#     app.run(debug=True)


# account
def register(username, email, password, mfa):
    c = db.cursor()
    c.execute("INSERT INTO ACCOUNT (username, email, password, mfa) "
              "VALUES (%s, %s, %s, %s)",
              (username, email, password, mfa))
    c.close()
    db.commit()


def change_password(username, password):
    c = db.cursor()
    c.execute("UPDATE ACCOUNT "
              "SET password = %s "
              "WHERE username = %s",
              (password, username))
    c.close()
    db.commit()


def delete_account(username):
    c = db.cursor()
    c.execute("DELETE FROM ACCOUNT "
              "WHERE username = %s",
              (username))
    c.close()
    db.commit()


# student
def add_student(student_id, username, name, email, degree, year_of_study):
    c = db.cursor()
    c.execute("INSERT INTO STUDENT (student_id, username, name, email, degree, year_of_study) "
              "VALUES (%s, %s, %s, %s, %s, %s)",
              (student_id, username, name, email, degree, year_of_study))
    c.close()
    db.commit()


def change_degree(student_id, degree):
    c = db.cursor()
    c.execute("UPDATE STUDENT "
              "SET degree = %s "
              "WHERE student_id = %s",
              (degree, student_id))
    c.close()
    db.commit()


def change_year_of_study(student_id, year_of_study):
    c = db.cursor()
    c.execute("UPDATE STUDENT "
              "SET year_of_study = %s "
              "WHERE student_id = %s",
              (year_of_study, student_id))
    c.close()
    db.commit()


def change_status(student_id, status):
    c = db.cursor()
    c.execute("UPDATE STUDENT "
              "SET status = %s "
              "WHERE student_id = %s",
              (status, student_id))
    c.close()
    db.commit()


def registered_in(student_id, section_id, status):
    c = db.cursor()
    c.execute("INSERT INTO REGISTERED_IN (student_id, section_id, status) "
              "VALUES (%s, %s, %s)", (student_id, section_id, status))
    c.close()
    db.commit()


# instructor
def add_instructor(name, email, office_hours, office_room):
    c = db.cursor()
    c.execute("INSERT INTO INSTRUCTOR (name, email, username, office_hours, office_room) "
              "VALUES (%s, %s, %s, %s)",
              (name, email, office_hours, office_room))
    c.close()
    db.commit()


def change_office_hours(email, office_hours):
    c = db.cursor()
    c.execute("UPDATE INSTRUCTOR "
              "SET office_hours = %s "
              "WHERE email = %s",
              (office_hours, email))
    c.close()
    db.commit()


def change_office_room(email, office_room):
    c = db.cursor()
    c.execute("UPDATE INSTRUCTOR "
              "SET office_room = %s "
              "WHERE email = %s",
              (office_room, email))
    c.close()
    db.commit()


# course
def add_course(course_code, course_name, course_description, prerequisite, antirequisite):
    c = db.cursor()
    c.execute("INSERT INTO COURSE (course_code, course_name, course_description, prerequisite, antirequisite) "
              "VALUES (%s, %s, %s, %s, %s)",
              (course_code, course_name, course_description, prerequisite, antirequisite))
    c.close()
    db.commit()


# section
def add_section(section_id, course_code, time, capacity, instructor_name):
    c = db.cursor()
    c.execute("INSERT INTO SECTION (section_id, course_code, time, capacity, instructor_name) "
              "VALUES (%s, %s, %s, %s, %s)",
              (section_id, course_code, time, capacity, instructor_name))
    c.close()
    db.commit()


def scheduled_in(section_id, slot_id):
    c = db.cursor()
    c.execute("INSERT INTO SCHEDULED_IN (section_id, slot_id) "
              "VALUES (%s, %s)", (section_id, slot_id))
    c.close()
    db.commit()


def held_in(section_id, room_number):
    c = db.cursor()
    c.execute("INSERT INTO HELD_IN (section_id, room_number) "
              "VALUES (%s, %s)", (section_id, room_number))
    c.close()
    db.commit()


def change_room(section_id, room_number):
    c = db.cursor()
    c.execute("UPDATE HELD_IN "
              "SET room_number = %s "
              "WHERE section_id = %s",
              (room_number, section_id))
    c.close()
    db.commit()


# time slot
def add_time_slot(slot_id, day, time):
    c = db.cursor()
    c.execute("INSERT INTO TIME_SLOT (slot_id, day, time) "
              "VALUES (%s, %s, %s)",
              (slot_id, day, time))
    c.close()
    db.commit()


# room
def add_room(room_number, building, capacity):
    c = db.cursor()
    c.execute("INSERT INTO ROOM (room_number, building, capacity) "
              "VALUES (%s, %s, %s)",
              (room_number, building, capacity))
    c.close()
    db.commit()

# c = db.cursor()
# c.execute("DROP TABLE INSTRUCTOR")
# c.execute("CREATE TABLE INSTRUCTOR ("
#           "name varchar(255),"
#           "email varchar(255),"
#           "username varchar(255),"
#           "office_hours varchar(255),"
#           "office_room varchar(255)"
#           ")")
# add_instructor("John", "john@mail.com", "john1234", "12:30 - 14:00 MWF", "ICT 110")
# change_office_hours("john@mail.com", "10:00 - 12:00 MWF")
# c.execute("DELETE FROM INSTRUCTOR WHERE name = \"john\"")
# db.commit()
# db.close()
