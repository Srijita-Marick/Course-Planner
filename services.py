from model import (db, SystemAdmin, Account, Student, Course, Section, Course_history, Time_slot, Room, Registered_in)

# SystemAdmin
def create_system_admin(admin_name, email, role = 'admin'):
    admin = SystemAdmin(admin_name=admin_name, email=email, role=role)
    db.session.add(admin)
    db.session.commit()
    return admin

def get_system_admin_by_email(email):
    return SystemAdmin.query.filter_by(email=email).first()

# Account
def create_account(username, email, password, mfa=False, admin_id=None):
    account = Account(username=username, email=email,password=password, mfa=mfa)
    db.session.add(account)
    db.session.commit()
    return account

def get_account_by_username(username):
    return Account.query.filter_by(username=username).first()

def get_account_by_email(email):
    return Account.query.filter_by(email=email).first()

def login_account(username, password):
    account = get_account_by_username(username)
    if account and account.password == password:
        return account
    return None

def reset_account_password_by_username(username, new_password):
    account = get_account_by_username(username)
    if account:
        account.password = new_password
        db.session.commit()
        return account
    return None

def reset_account_password_by_email(email, new_password):
    account = get_account_by_email(email)
    if account:
        account.password = new_password
        db.session.commit()
        return account
    return None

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

def get_student_name(student_id):
    student = get_student_by_id(student_id)
    return student.name if student else None

def get_student_ucid(student_id):
    student = get_student_by_id(student_id)
    return student_id

# Course
def create_course(course_code, course_name, course_description=None, prerequisite=None, antirequisite=None):
    course = Course(course_code=course_code, course_name=course_name, course_description=course_description, 
                    prerequisite=prerequisite, antirequisite=antirequisite)
    db.session.add(course)
    db.session.commit()
    return course

def get_course_by_code(course_code):
    return Course.query.filter_by(course_code=course_code).first()
  
def get_course_by_name(name_substring):
    # basic search by name
    return Course.query.filter(Course.course_name.ilike(f"%{name_substring}%")).all()

def get_all_courses():
    return Course.query.all()

# Section
def create_section(section_id, course_code, slot_id, capacity, instructor, room_number):
    section = Section(section_id=section_id, course_code=course_code, slot_id=slot_id, capacity=capacity, instructor=instructor, room_number=room_number)
    db.session.add(section)
    db.session.commit()
    return section

def get_section_by_id(section_id):
    return Section.query.filter_by(section_id=section_id).first()

def get_sections_by_course_code(course_code):
    return Section.query.filter_by(course_code=course_code).all()

def get_courses_taken(student_id):
    return Course_history.query.filter_by(student_id=student_id).all()

def create_list_of_enrolled_courses(student_id):
    result = (
        db.session.query(
            Course.course_name,
            Course.course_description,
            Course.prerequisite,
            Course.antirequisite,
            Section.course_code,
            Section.instructor,
            Section.room_number,
            Registered_in.section_id,
            Time_slot.day,
            Time_slot.time
        )
        .join(Section, Registered_in.section_id==Section.section_id)
        .join(Course, Section.course_code==Course.course_code)
        .join(Time_slot, Section.slot_id==Time_slot.slot_id)
        .filter(Registered_in.student_id==student_id)
        .filter(Registered_in.status=='enrolled')
        .all()
    )
    return result

def create_list_of_waitlisted_courses(student_id):
    result = (
        db.session.query(
            Course.course_name,
            Course.course_description,
            Course.prerequisite,
            Course.antirequisite,
            Section.course_code,
            Section.instructor,
            Section.room_number,
            Registered_in.section_id,
            Time_slot.day,
            Time_slot.time
        )
        .join(Section, Registered_in.section_id==Section.section_id)
        .join(Course, Section.course_code==Course.course_code)
        .join(Time_slot, Section.slot_id==Time_slot.slot_id)
        .filter(Registered_in.student_id==student_id)
        .filter(Registered_in.status=='waitlisted')
        .all()
    )
    return result

