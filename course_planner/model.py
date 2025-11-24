from course_planner.extensions import db
from datetime import datetime, timedelta

#1. Account table
class Account(db.Model):
    __tablename__ = "ACCOUNT"

    username = db.Column(db.String(50), primary_key=True, unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    mfa = db.Column(db.String(100), nullable=True) # For testing, it is string

    admin = db.relationship("SystemAdmin", back_populates="accounts", uselist=False, cascade="all, delete-orphan", foreign_keys="[SystemAdmin.username]")
    admin_email = db.relationship("SystemAdmin", back_populates="emails", uselist=False, cascade="all, delete-orphan", foreign_keys="[SystemAdmin.email]")
    students = db.relationship("Student", back_populates="accounts", uselist=False, cascade="all, delete-orphan", foreign_keys="[Student.username]")

#2. System_Admin table
class SystemAdmin(db.Model):
    __tablename__ = "SYSTEM_ADMIN"

    username = db.Column(db.String(50), db.ForeignKey('ACCOUNT.username'), primary_key=True, unique=True, nullable=False)
    admin_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), db.ForeignKey('ACCOUNT.email'), unique=True, nullable=False)

    accounts = db.relationship("Account", foreign_keys=[username],  back_populates="admin")
    emails = db.relationship("Account", foreign_keys=[email],  back_populates="admin_email")

#3. Student table
class Student(db.Model):
    __tablename__ = "STUDENT"

    username = db.Column(db.String(50), db.ForeignKey('ACCOUNT.username'), primary_key=True, unique=True, nullable=False)
    student_id = db.Column(db.Integer, unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), db.ForeignKey('ACCOUNT.email'), unique=True, nullable=False)
    degree = db.Column(db.String(100), nullable=False)
    year_of_study = db.Column(db.Integer, nullable=False)

    accounts = db.relationship("Account", foreign_keys=[username], back_populates="students")
    registrations = db.relationship("Registered_in", back_populates="students", cascade="all, delete-orphan", lazy=True)
    student_history = db.relationship("Course_history", back_populates="id", cascade="all, delete-orphan", lazy=True)

#4. Course table
class Course(db.Model):
    __tablename__ = "COURSE"

    course_code = db.Column(db.String(10), primary_key=True, unique=True, nullable=False)
    course_name = db.Column(db.String(100), nullable=False)
    course_description = db.Column(db.Text, nullable=True)
    prerequisite = db.Column(db.String(100), nullable=True)
    antirequisite = db.Column(db.String(100), nullable=True)
    # credits = db.Column(db.Integer, nullable=False)                 #added credits, not in relational schema

    sections = db.relationship("Section", back_populates="courses", cascade="all, delete-orphan", lazy=True)
    course_history = db.relationship("Course_history", back_populates="code", cascade="all, delete-orphan", lazy=True)

#5. Room table
class Room(db.Model):
    __tablename__ = "ROOM"

    room_number = db.Column(db.String(100), primary_key=True, nullable=False)
    building = db.Column(db.String(100), nullable=False)
    capacity =db.Column(db.Integer, nullable=False)

    held_in = db.relationship("Held_in", back_populates="rooms", cascade="all, delete-orphan", lazy=True)
    sections = db.relationship("Section", back_populates="rooms", cascade="all, delete-orphan", lazy=True)

#6. Time Slot table
class Time_slot(db.Model):
    __tablename__ = "TIME_SLOT"

    slot_id = db.Column(db.Integer, primary_key=True, nullable=False)
    day = db.Column(db.String(10), nullable=False)
    start = db.Column(db.String(10), nullable=False)
    end = db.Column(db.String(10), nullable=False)

    held_in = db.relationship("Held_in", back_populates="slots", lazy=True)
    sections = db.relationship("Section", back_populates="slots", lazy=True)

#7. Course_history Table
class Course_history(db.Model):
    __tablename__ = "COURSE_HISTORY"

    student_id = db.Column(db.Integer, db.ForeignKey('STUDENT.student_id'), primary_key=True, nullable=False)
    course_code = db.Column(db.String(200), db.ForeignKey('COURSE.course_code'), primary_key=True, nullable=False)
    grade = db.Column(db.String(200), nullable=False)

    id = db.relationship("Student", foreign_keys=[student_id], back_populates="student_history")
    code = db.relationship("Course", foreign_keys=[course_code], back_populates="course_history")

#8. Section table
class Section(db.Model):
    __tablename__ = "SECTION"

    section_id = db.Column(db.Integer, primary_key=True, nullable=False)             # Primary Key
    course_code = db.Column(db.String(10), db.ForeignKey('COURSE.course_code'), nullable=False)
    slot_id = db.Column(db.Integer, db.ForeignKey("TIME_SLOT.slot_id"), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    current_student_number = db.Column(db.Integer, nullable=False)
    instructor = db.Column(db.String(100), nullable=False)
    room_number = db.Column(db.String(100), db.ForeignKey("ROOM.room_number"), nullable=False)

    courses = db.relationship("Course", back_populates="sections")
    slots = db.relationship("Time_slot", back_populates="sections")
    rooms = db.relationship("Room", back_populates="sections")
    registrations = db.relationship("Registered_in", back_populates="sections", cascade="all, delete-orphan")
    held_in = db.relationship("Held_in", back_populates="sections", cascade="all, delete-orphan")

#9. Registered In Table
class Registered_in(db.Model):
    __tablename__ = "REGISTERED_IN"

    student_id = db.Column(db.Integer, db.ForeignKey('STUDENT.student_id'), nullable=False, primary_key=True)
    section_id = db.Column(db.Integer, db.ForeignKey('SECTION.section_id'), nullable=False, primary_key=True)
    status = db.Column(db.String(20), nullable=False, default="enrolled")

    students = db.relationship("Student", back_populates="registrations")
    sections = db.relationship("Section", back_populates="registrations")

#10. Held In Table
class Held_in(db.Model):
    __tablename__ = "HELD_IN"

    section_id = db.Column(db.Integer, db.ForeignKey('SECTION.section_id'), nullable=False, primary_key=True)
    room_number = db.Column(db.String(100), db.ForeignKey('ROOM.room_number'), nullable=False)
    slot_id = db.Column(db.Integer, db.ForeignKey('TIME_SLOT.slot_id'), nullable=False)

    sections = db.relationship("Section", back_populates="held_in", lazy=True)
    rooms = db.relationship("Room", back_populates="held_in", lazy=True)
    slots = db.relationship("Time_slot", back_populates="held_in", lazy=True)
