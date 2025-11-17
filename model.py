from course_planner import db

#1. System_Admin table
class SystemAdmin(db.Model):
    __tablename__ = "system_admin"

    admin_id = db.Column(db.Integer, primary_key=True)              # Primary Key
    role = db.Column(db.String(50), nullable=False)
    admin_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)


#2. Account table
class Account(db.Model):
    __tablename__ = "account"

    username = db.Column(db.String(50), primary_key=True)          # Primary Key
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    mfa = db.Column(db.Boolean, default=False)

    # Foreign Key to System_Admin
    admin_id = db.Column(db.Integer, db.ForeignKey('system_admin.admin_id'))


#3. Student table
class Student(db.Model):
    __tablename__ = "student"

    username = db.Column(db.String(50), db.ForeignKey('account.username'))
    student_id = db.Column(db.Integer, primary_key=True)            # Primary Key
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    degree = db.Column(db.String(120), nullable=False)
    year_of_study = db.Column(db.Integer, nullable=False)


#4. Instructor table
class Instructor(db.Model):
    __tablename__ = "instructor"

    email = db.Column(db.String(120), primary_key=True)             # Primary Key
    name = db.Column(db.String(120), nullable=False)
    office_hours = db.Column(db.String(120), nullable=True)
    office_room = db.Column(db.String(50), nullable=True)
    

#5. Course table
class Course(db.Model):
    __tablename__ = "course"

    course_code = db.Column(db.String(10), primary_key=True)          # Primary Key
    course_name = db.Column(db.String(120), nullable=False)
    course_description = db.Column(db.Text, nullable=True)
    prerequisites = db.Column(db.String(120), nullable=True)
    antirequisites = db.Column(db.String(120), nullable=True)
    credits = db.Column(db.Integer, nullable=False)                 #added credits, not in relational schema 


#6. Section table
class Section(db.Model):
    __tablename__ = "section"

    section_id = db.Column(db.Integer, primary_key=True)             # Primary Key
    course_code = db.Column(db.String(10), db.ForeignKey('course.course_code'))
    time = db.Column(db.String(50), nullable=False)
    capacity = db.Column(db.Integer, nullable=False)
    email = db.Column(db.String(120), db.ForeignKey("instructor.email"), nullable=False, index=True)  # Foreign Key to Instructor

