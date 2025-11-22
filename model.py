from course_planner import db
from datetime import datetime, timedelta

#1. System_Admin table
class SystemAdmin(db.Model):
    __tablename__ = "SYSTEM_ADMIN"

    admin_id = db.Column(db.Integer, primary_key=True)              # Primary Key
    role = db.Column(db.String(50), nullable=False)
    admin_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    accounts = db.relationship("Account", back_populates="admin")


#2. Account table
class Account(db.Model):
    __tablename__ = "ACCOUNT"

    username = db.Column(db.String(50), primary_key=True)          # Primary Key
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    mfa = db.Column(db.Boolean, default=False)
    admin_id = db.Column(db.Integer, db.ForeignKey('SYSTEM_ADMIN.admin_id')) # Foreign Key to System_Admin

    admin = db.relationship("SystemAdmin", back_populates="accounts")    

    student = db.relationship("Student", back_populates="account", uselist=False)


#3. Student table
class Student(db.Model):
    __tablename__ = "STUDENT"

    username = db.Column(db.String(50), db.ForeignKey('ACCOUNT.username'))
    student_id = db.Column(db.Integer, primary_key=True)            # Primary Key
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    degree = db.Column(db.String(120), nullable=False)
    year_of_study = db.Column(db.Integer, nullable=False)

    account = db.relationship("Account", back_populates="student")
    registrations = db.relationship("RegisteredIn", back_populates="student", cascade="all, delete-orphan", lazy=True)


#4. Instructor table
class Instructor(db.Model):
    __tablename__ = "INSTRUCTOR"

    email = db.Column(db.String(120), primary_key=True)             # Primary Key
    name = db.Column(db.String(120), nullable=False)
    office_hours = db.Column(db.String(120), nullable=True)
    office_room = db.Column(db.String(50), nullable=True)

    sections = db.relationship("Section", back_populates="instructor")


#5. Course table
class Course(db.Model):
    __tablename__ = "COURSE"

    course_code = db.Column(db.String(10), primary_key=True)          # Primary Key
    course_name = db.Column(db.String(120), nullable=False)
    course_description = db.Column(db.Text, nullable=True)
    prerequisite = db.Column(db.String(120), nullable=True)
    antirequisite = db.Column(db.String(120), nullable=True)
    credits = db.Column(db.Integer, nullable=False)                 #added credits, not in relational schema

    sections = db.relationship("Section", back_populates="course",lazy=True)


#6. Section table
class Section(db.Model):
    __tablename__ = "SECTION"

    section_id = db.Column(db.Integer, primary_key=True)             # Primary Key
    course_code = db.Column(db.String(10), db.ForeignKey('COURSE.course_code'))
    time = db.Column(db.String(50), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    instructor_email = db.Column(db.String(120), db.ForeignKey("INSTRUCTOR.email"), nullable=False, index=True)  # Foreign Key to Instructor

    course = db.relationship("Course", back_populates="sections")
    instructor = db.relationship("Instructor", back_populates="sections")
    registrations = db.relationship("RegisteredIn", back_populates="section", cascade="all, delete-orphan", lazy=True)
    schedules = db.relationship("ScheduledIn", back_populates="section", cascade="all, delete-orphan", lazy=True)
    rooms_held = db.relationship("HeldIn", back_populates="section", cascade="all, delete-orphan", lazy=True)

#7. Time Slot table
class time_slot(db.Model):
    __tablename__ = "TIME_SLOT"

    slot_id = db.Column(db.Integer, primary_key=True, nullable=False)
    day = db.Column(db.String(10), nullable=False)
    time = db.Column(db.String(10), nullable=False)

#8. Room table
class room(db.Model):
    __tablename__ = "ROOM"

    room_number = db.Column(db.String(100), primary_key=True, nullable=False)
    building = db.Column(db.String(100), nullable=False)
    capacity =db.Column(db.Integer, nullable=False)

#9. Registered In Table
class registered_in(db.Model):
    __tablename__ = "REGISTERED_IN"

    student_id = db.Column(db.Integer, db.ForeignKey('STUDENT.student_id'), nullable=False, primary_key=True)
    section_id = db.Coulmn(db.Integer, db.ForeignKey('SECTION.section_id'), nullable=False)
    status = db.Column(db.String(50), nullable=False)

#10 Scheduled In Table
class scheduled_in(db.Model):
    __tablename__ = "SCHEDULED_IN"

    section_id = db.Column(db.Integer, db.ForeignKey('SECTION.section_id'), nullable=False, primary_key=True)
    slot_id = db.Column(db.Integer, db.ForeignKey('TIME_SLOT.slot_id'), nullable=False, primary_key=True)

#11 Held In Table
class held_in(db.Model):
    __tablename__ = "HELD_IN"

    section_id = db.Column(db.Integer, db.ForeignKey('SECTION.section_id'), nullable=False, primary_key=True)
    room_number = db.Column(db.Integer, db.ForeignKey('ROOM.room_number'), nullable=False, primary_key=True)
