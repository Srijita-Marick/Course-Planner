from model import ( db,SystemAdmin, Account, Student, Instructor, Course, Section)

# SystemAdmin
def create_system_admin(admin_name, email, role = 'admin'):
    admin = SystemAdmin(admin_name=admin_name, email=email, role=role)
    db.session.add(admin)
    db.session.commit()
    return admin

def get_system_admin_by_email(email):
    return SystemAdmin.query.filter_by(email=email).first()


# Student
def create_student(username, student_id, name, email, degree, year_of_study):
    student = Student(username=username, student_id=student_id, name=name, email=email, degree=degree, year_of_study=year_of_study)
    db.session.add(student)
    db.session.commit()
    return student

def get_student_by_username(username):
    return Student.query.filter_by(username=username).first()

def get_student_by_id(student_id):
    return Student.query.filter_by(student_id=student_id).first()


# Instructor
def create_instructor(email, name, office_hours=None, office_room=None):
    instructor = Instructor(email=email, name=name, office_hours=office_hours, office_room=office_room)
    db.session.add(instructor)
    db.session.commit()
    return instructor

def get_instructor_by_email(email):
    return Instructor.query.filter_by(email=email).first()


# Course
def create_course(course_code, course_name, course_description=None, prerequisite=None, antirequisite=None):
    course = Course(course_code=course_code, course_name=course_name, course_description=course_description, 
                    prerequisite=prerequisite, antirequisite=antirequisite)
    db.session.add(course)
    db.session.commit()
    return course

def get_course_by_code(course_code):
    return Course.query.filter_by(course_code=course_code).first()
  
def get_all_courses():
    return Course.query.all()

